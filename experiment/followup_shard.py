"""Spread a followup.py stage over several GPU jobs. followup.py is not changed.

  python3 followup_shard.py 1/2     position --data ... --out results/test_shard1 ...
  python3 followup_shard.py reverse position --data ... --out results/test_rev ...

"i/n" takes the items whose position in the data file is i modulo n.
"reverse" works through the job list from its end, so it can run next to a job
that is already working from the start; the two are stopped when they meet.
Each extra job needs its own results folder (own output file and cache); its
rows are appended to the main file afterwards, without duplicates.
"""
import sys

import followup

spec = sys.argv[1]
if spec == "reverse":
    _run = followup.run_jobs
    followup.run_jobs = lambda jobs, fn, workers, label: _run(jobs[::-1], fn, workers, label)
else:
    shard, parts = (int(x) for x in spec.split("/"))
    _load = followup.load_items
    followup.load_items = lambda path, limit: [it for i, it in enumerate(_load(path, limit))
                                               if i % parts == shard]
sys.argv = [sys.argv[0]] + sys.argv[2:]
followup.main()
