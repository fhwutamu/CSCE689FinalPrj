"""Run a followup_attack.py stage on one part of the items (shard i/n = items
whose position in the data file is i modulo n). Give each shard its own --out
folder; followup_attack.py itself is not changed.

  python3 fa_shard.py 1/2 reorder --data ... --run 1 --systems D --out results/test_s1 ...
"""
import sys

import followup_attack

shard, parts = (int(x) for x in sys.argv[1].split("/"))
_load = followup_attack.load_items
followup_attack.load_items = lambda path, limit: [it for i, it in enumerate(_load(path, limit))
                                                  if i % parts == shard]
sys.argv = [sys.argv[0]] + sys.argv[2:]
followup_attack.main()
