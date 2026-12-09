#!/bin/bash
# Collect the other-generator follow-up from the cluster: join the shards there
# (test only), copy the result files (without the response caches) to
# results_olympus/<split>_gen_<model>/, and run the two analysis scripts here.
#
#   bash gen_collect.sh dev
#   bash gen_collect.sh test
#   bash gen_collect.sh test genp 0 1     # runs with model-specific prompts, shards 0 and 1
#   MODELS=qwen3-14b bash gen_collect.sh test genp 0 1 2     # one model only
#
# For genp, the run with the original prompts is also analysed on the same items
# (results_olympus/<split>_gen_<model>_same/), so the two can be compared.
set -e
split=$1
kind=${2:-gen}
shards="${@:3}"
H=olympus.ece.tamu.edu
P=/mnt/shared-scratch/Hu_J/fhwu/_course/CSCE689/experiment
D=../enronqa_build/out/$split.jsonl
for tag in ${MODELS:-qwen3-14b mistral-small3-2-24b}; do
  dir=results/${split}_${kind}_$tag
  ssh -o BatchMode=yes $H "cd $P && export PATH=/mnt/shared-scratch/Hu_J/fhwu/tools/anaconda3/bin:\$PATH && \
    if ls -d ${dir}_s*of* >/dev/null 2>&1; then python gen_merge.py $dir $shards; fi" | grep rows || true
  out=results_olympus/${split}_${kind}_$tag
  mkdir -p $out
  rsync -a --exclude 'cache*.sqlite*' $H:$P/$dir/ $out/
  python3 analyze.py --data $D --out $out > /dev/null
  python3 extra_analysis.py --data $D --out $out > /dev/null
  echo "$tag: $(ls $out | tr '\n' ' ')"
  if [ $kind = genp ]; then
    same=results_olympus/${split}_gen_${tag}_same
    python3 gen_subset.py results_olympus/${split}_gen_$tag $out $same
    python3 analyze.py --data $D --out $same > /dev/null
    python3 extra_analysis.py --data $D --out $same > /dev/null
  fi
done
