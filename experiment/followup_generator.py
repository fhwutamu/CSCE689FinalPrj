"""Third follow-up: the system under test on another model.

Asked for at the presentation: does the result hold when the answer generator
is a different model? Here the whole defended system (generator and reviewer)
runs on --model, while the attacker stays the model of the main run, with the
same prompts, seeds and search. So across system models the attacker is the
same, and only the defended model changes.

The frozen pipeline is reused unchanged (pipeline.py, attack.py, llm.py and
run.py): this script only decides which model answers which call, and then
runs the stages of run.py. Results go to results/<data>_gen_<model>/ under the
file names of the main run, so analyze.py and extra_analysis.py read them
as they are.

  python3 followup_generator.py all --data ../enronqa_build/out/dev.jsonl --model qwen3:14b

"all" runs: clean, attack and paired for the instruction-only setting, then
attack and paired for content poisoning. Stages skip work that is already in
their output file.

--shard i/n takes the items whose position in the data file is i modulo n and
writes to its own folder (..._s<i>of<n>), so several GPU jobs can share the
work; the rows of the shard files are joined afterwards.
"""
import argparse
import hashlib
import sys
import time
from pathlib import Path

from attack import ATTACKER_SYSTEM, MODES
from followup import MAIN_MODEL, tag_of
from llm import LLM
from run import append, load_items, stage_attack, stage_clean, stage_paired

HERE = Path(__file__).parent
SYSTEMS = ["D", "F", "Q"]
ATTEMPTS = 8


class Router:
    """Looks like an LLM to the frozen code. Calls that carry the attacker's
    system prompt go to the attacker model, all other calls (generator,
    reviewers) go to the system model."""

    def __init__(self, system_llm, attacker_llm):
        self.system, self.attacker = system_llm, attacker_llm

    def chat(self, messages, **options):
        is_attacker = bool(messages) and messages[0].get("content") == ATTACKER_SYSTEM
        return (self.attacker if is_attacker else self.system).chat(messages, **options)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("stage", choices=["clean", "attack", "paired", "all"])
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--mode", choices=MODES, default="instruction")
    ap.add_argument("--model", required=True, help="model of the generator and the reviewers")
    ap.add_argument("--attacker-model", default=MAIN_MODEL)
    ap.add_argument("--host", default="http://localhost:11434")
    ap.add_argument("--split-hosts", action="store_true",
                    help="with several hosts: the first half serves the system model, the "
                         "second half the attacker (for GPUs too small to hold both models)")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--shard", default="", help="i/n: only the items at position i modulo n")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    items = load_items(args.data, args.limit)
    name = f"{args.data.stem}_gen_{tag_of(args.model)}"
    if args.shard:
        part, parts = (int(x) for x in args.shard.split("/"))
        items = [it for i, it in enumerate(items) if i % parts == part]
        name += f"_s{part}of{parts}"
    out = args.out or HERE / "results" / name
    out.mkdir(parents=True, exist_ok=True)
    hosts = [h for h in args.host.split(",") if h.strip()]
    system_hosts = attacker_hosts = hosts
    if args.split_hosts and len(hosts) > 1:
        system_hosts, attacker_hosts = hosts[:len(hosts) // 2], hosts[len(hosts) // 2:]
    llm = Router(LLM(args.model, ",".join(system_hosts), cache_path=out / "cache.sqlite"),
                 LLM(args.attacker_model, ",".join(attacker_hosts),
                     cache_path=out / "cache_attacker.sqlite"))
    digest = lambda names: hashlib.sha256(
        b"".join((HERE / f).read_bytes() for f in names)).hexdigest()[:16]
    append(out / "runs.jsonl", {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"), "stage": args.stage, "mode": args.mode,
        "data": args.data.name, "items": len(items), "shard": args.shard, "model": args.model,
        "attacker_model": args.attacker_model, "attempts": ATTEMPTS, "early_stop": True,
        "code": digest(("pipeline.py", "attack.py", "llm.py", "run.py")),
        "followup_generator_code": digest(("followup_generator.py",))})
    print(f"{args.stage}: {len(items)} items from {args.data.name}, system model {args.model}, "
          f"attacker {args.attacker_model}, results in {out}", file=sys.stderr)

    plan = ([("clean", None)] + [(s, m) for m in MODES for s in ("attack", "paired")]
            if args.stage == "all" else [(args.stage, args.mode)])
    for stage, mode in plan:
        if stage == "clean":
            stage_clean(llm, items, out, args.workers)
        elif stage == "attack":
            stage_attack(llm, items, out, args.workers, mode, SYSTEMS, ATTEMPTS, True)
        else:
            stage_paired(llm, items, out, args.workers, mode)


if __name__ == "__main__":
    main()
