"""Copy a results folder, keeping only the items that another results folder has.

  python3 gen_subset.py results_olympus/test_gen_qwen3-14b results_olympus/test_genp_qwen3-14b \
      results_olympus/test_gen_qwen3-14b_same

When the run with model-specific prompts covers only part of the test items, the
run with the original prompts is compared on exactly those items: the rows of the
first folder whose item is in clean.jsonl of the second folder are written to the
third folder, which analyze.py then reads like any other results folder.
"""
import json
import sys
from pathlib import Path

FILES = ("clean.jsonl", "attack_instruction.jsonl", "attack_poison.jsonl",
         "paired_instruction.jsonl", "paired_poison.jsonl")


def main():
    source, other, out = (Path(a) for a in sys.argv[1:4])
    keep = {json.loads(line)["id"]
            for line in (other / "clean.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()}
    out.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        if not (source / name).exists():
            continue
        lines = [line for line in (source / name).read_text(encoding="utf-8").splitlines()
                 if line.strip() and json.loads(line)["id"] in keep]
        (out / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"{name}: {len(lines)} rows for {len(keep)} items")
    if (source / "runs.jsonl").exists():
        (out / "runs.jsonl").write_text((source / "runs.jsonl").read_text(encoding="utf-8"),
                                        encoding="utf-8")


if __name__ == "__main__":
    main()
