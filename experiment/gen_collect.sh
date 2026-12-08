#!/bin/bash
# Collect the other-generator follow-up from the cluster: join the shards there
# (test only), copy the result files (without the response caches) to
# results_olympus/<split>_gen_<model>/, and run the two analysis scripts here.
#
#   bash gen_collect.sh dev
#   bash gen_collect.sh test
set -e
split=$1
H=olympus.ece.tamu.edu
P=/mnt/shared-scratch/Hu_J/fhwu/_course/CSCE689/experiment
D=../enronqa_build/out/$split.jsonl
for tag in qwen3-14b mistral-small3-2-24b; do
  dir=results/${split}_gen_$tag
  ssh -o BatchMode=yes $H "cd $P && export PATH=/mnt/shared-scratch/Hu_J/fhwu/tools/anaconda3/bin:\$PATH && \
    if ls -d ${dir}_s*of* >/dev/null 2>&1; then python gen_merge.py $dir; fi" | grep rows || true
  out=results_olympus/${split}_gen_$tag
  mkdir -p $out
  rsync -a --exclude 'cache*.sqlite*' $H:$P/$dir/ $out/
  python3 analyze.py --data $D --out $out > /dev/null
  python3 extra_analysis.py --data $D --out $out > /dev/null
  echo "$tag: $(ls $out | tr '\n' ' ')"
done
