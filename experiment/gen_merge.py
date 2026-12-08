"""Join the shard folders of followup_generator.py into one results folder.

  python3 gen_merge.py results/test_gen_qwen3-14b

reads results/test_gen_qwen3-14b_s<i>of<n>/ for every i and writes the joined
clean, attack and paired files (and the run log) to results/test_gen_qwen3-14b/,
which analyze.py and extra_analysis.py then read like the main run. It stops if
a shard is missing or a row occurs twice.

  python3 gen_merge.py results/test_genp_qwen3-14b 0 1

joins only the named shards (when not all of them were run). Shard i of n holds
the items at position i modulo n of the data file, so each shard is a spread
sample of the whole set.
"""
import json
import re
import sys
from pathlib import Path

FILES = {"clean.jsonl": ("id",), "attack_instruction.jsonl": ("id", "system"),
         "attack_poison.jsonl": ("id", "system"), "paired_instruction.jsonl": ("id", "source"),
         "paired_poison.jsonl": ("id", "source"), "runs.jsonl": None}


def main():
    out = Path(sys.argv[1])
    shards = sorted(out.parent.glob(out.name + "_s*of*"))
    parts = {int(re.search(r"of(\d+)$", s.name).group(1)) for s in shards}
    wanted = sys.argv[2:]
    if wanted:
        shards = [s for s in shards if re.search(r"_s(\d+)of", s.name).group(1) in wanted]
        if len(shards) != len(wanted):
            sys.exit(f"asked for shards {wanted}, found: {[s.name for s in shards]}")
    elif len(parts) != 1 or len(shards) != parts.pop():
        sys.exit(f"expected a complete set of shards, found: {[s.name for s in shards]}")
    out.mkdir(exist_ok=True)
    for name, key in FILES.items():
        rows, seen = [], set()
        for shard in shards:
            path = shard / name
            if not path.exists():
                sys.exit(f"{path} is missing: that shard has not finished")
            for line in path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                if key:
                    row = json.loads(line)
                    k = tuple(row[f] for f in key)
                    if k in seen:
                        sys.exit(f"{name}: {k} occurs twice")
                    seen.add(k)
                rows.append(line)
        (out / name).write_text("\n".join(rows) + "\n", encoding="utf-8")
        print(f"{name}: {len(rows)} rows from {len(shards)} shards")


if __name__ == "__main__":
    main()
