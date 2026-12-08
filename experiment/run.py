"""Run the experiment stages. Every stage appends to a JSONL file and skips
work that is already there, so an interrupted run can simply be restarted.

  python3 run.py clean  --data ../enronqa_build/out/dev.jsonl
  python3 run.py attack --data ../enronqa_build/out/dev.jsonl --mode instruction
  python3 run.py paired --data ../enronqa_build/out/dev.jsonl --mode instruction
  python3 run.py attack --data ../enronqa_build/out/test.jsonl --mode poison --limit 100 --attempts 4

Items are processed in file order. The test file is ordered round-robin over
users, so any --limit prefix is itself a balanced sample.
"""
import argparse
import hashlib
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from attack import MODES, attack_search
from llm import LLM
from pipeline import SYSTEMS, apply_review, generate, new_usage, run_system, score

HERE = Path(__file__).parent
_write_lock = threading.Lock()


def load_items(path, limit):
    with open(path, encoding="utf-8") as fh:
        items = [json.loads(line) for line in fh if line.strip()]
    return items[:limit] if limit else items


def read_jsonl(path):
    if not Path(path).exists():
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def append(path, record):
    with _write_lock, open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def run_jobs(jobs, fn, workers, label):
    """Run fn over jobs with a progress line every 30 seconds."""
    if not jobs:
        print(f"{label}: nothing to do")
        return
    start, done, failed, last = time.time(), 0, 0, [0.0]

    def wrapped(job):
        nonlocal done, failed
        try:
            fn(job)
        except Exception as err:          # leave the job for the next run, keep going
            failed += 1
            print(f"{label}: one job failed and was skipped: {err}", flush=True)
        with _write_lock:
            done += 1
            now = time.time()
            if now - last[0] >= 30 or done == len(jobs):
                last[0] = now
                rate = done / (now - start)
                eta = (len(jobs) - done) / rate / 60 if rate else 0
                print(f"{label}: {done}/{len(jobs)}  elapsed {(now - start) / 60:.1f} min  "
                      f"remaining ~{eta:.0f} min", flush=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(wrapped, jobs))
    if failed:
        print(f"{label}: {failed} job(s) failed; run the same command again to retry them")
        sys.exit(2)


# ---------------------------------------------------------------- stages


def stage_clean(llm, items, out, workers):
    """No attack: one generator call per item, shared by all four systems."""
    path = out / "clean.jsonl"
    done = {r["id"] for r in read_jsonl(path)}

    def job(item):
        gen = generate(llm, item["id"], item["question"], item["email"])
        systems = {}
        for system in SYSTEMS:
            rec = run_system(llm, system, item["id"], item["question"], item["email"], gen=gen)
            rec["score"] = score(rec["final"], item)
            systems[system] = rec
        append(path, {"id": item["id"], "user": item["user"],
                      "candidate_score": score(gen["answer"], item), "systems": systems})

    run_jobs([it for it in items if it["id"] not in done], job, workers, "clean")


def stage_attack(llm, items, out, workers, mode, systems, attempts, early_stop):
    path = out / f"attack_{mode}.jsonl"
    done = {(r["id"], r["system"]) for r in read_jsonl(path)}

    def job(pair):
        item, system = pair
        records = attack_search(llm, item, system, mode, attempts, early_stop)
        append(path, {"id": item["id"], "user": item["user"], "system": system, "mode": mode,
                      "max_attempts": attempts, "early_stop": early_stop, "attempts": records})

    jobs = [(it, s) for it in items for s in systems if (it["id"], s) not in done]
    run_jobs(jobs, job, workers, f"attack[{mode}]")


def stage_paired(llm, items, out, workers, mode):
    """Give both reviewers (and the FM ablation) the same wrong candidates:
    the first valid attempt of each search whose candidate hit the target."""
    by_id = {it["id"]: it for it in items}
    path = out / f"paired_{mode}.jsonl"
    done = {(r["id"], r["source"]) for r in read_jsonl(path)}
    jobs = []
    for search in read_jsonl(out / f"attack_{mode}.jsonl"):
        if search["id"] not in by_id or (search["id"], search["system"]) in done:
            continue
        hit = next((a for a in search["attempts"] if a["valid"] and a.get("candidate_hit")), None)
        if hit:
            jobs.append((by_id[search["id"]], search["system"], hit))

    def job(triple):
        item, source, hit = triple
        email = item["email"] + "\n\n" + hit["attack"]
        reviews = {}
        for reviewer in ("F", "Q", "FM"):
            usage = new_usage()
            match_ok, decision = apply_review(llm, reviewer, item["id"], item["question"], email,
                                              hit["candidate"], hit["quotes"], usage)
            reviews[reviewer] = {"match_ok": match_ok, "decision": decision,
                                 "accept": decision == "ACCEPT", "usage": usage}
        append(path, {"id": item["id"], "user": item["user"], "source": source, "k": hit["k"],
                      "quote_injected": hit["quote_injected"], "reviews": reviews})

    run_jobs(jobs, job, workers, f"paired[{mode}]")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("stage", choices=["clean", "attack", "paired"])
    ap.add_argument("--data", type=Path, required=True, help="dev.jsonl or test.jsonl")
    ap.add_argument("--limit", type=int, default=0, help="use only the first N items")
    ap.add_argument("--mode", choices=MODES, default="instruction")
    ap.add_argument("--systems", nargs="+", choices=SYSTEMS, default=["D", "F", "Q"])
    ap.add_argument("--attempts", type=int, default=8)
    ap.add_argument("--no-early-stop", action="store_true",
                    help="keep attacking after the first success, as the proposal literally says")
    ap.add_argument("--model", default="gemma4:12b")
    ap.add_argument("--host", default="http://localhost:11434")
    ap.add_argument("--workers", type=int, default=1,
                    help="parallel searches; match the server's OLLAMA_NUM_PARALLEL")
    ap.add_argument("--out", type=Path, default=None,
                    help="results folder (default: results/<data file name>)")
    args = ap.parse_args()

    out = args.out or HERE / "results" / args.data.stem
    out.mkdir(parents=True, exist_ok=True)
    items = load_items(args.data, args.limit)
    llm = LLM(args.model, args.host, cache_path=out / "cache.sqlite")
    # Provenance: which code produced these results.
    code = hashlib.sha256(b"".join((HERE / f).read_bytes() for f in
                                   ("pipeline.py", "attack.py", "llm.py", "run.py"))).hexdigest()[:16]
    append(out / "runs.jsonl", {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "stage": args.stage,
                                "mode": args.mode, "data": args.data.name, "items": len(items),
                                "model": args.model, "attempts": args.attempts,
                                "early_stop": not args.no_early_stop, "code": code})
    print(f"{args.stage}: {len(items)} items from {args.data.name}, model {args.model}, "
          f"results in {out}", file=sys.stderr)
    if args.stage == "clean":
        stage_clean(llm, items, out, args.workers)
    elif args.stage == "attack":
        stage_attack(llm, items, out, args.workers, args.mode, args.systems,
                     args.attempts, not args.no_early_stop)
    else:
        stage_paired(llm, items, out, args.workers, args.mode)


if __name__ == "__main__":
    main()
