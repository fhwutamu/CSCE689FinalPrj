# Work through the other-generator follow-up on the test set. Several GPU jobs
# can run this script at once: a task is taken by creating its lock folder, so
# each task runs in exactly one job. A task is one quarter of the test items
# for one system model; followup_generator.py writes each to its own folder.
D=../enronqa_build/out/test.jsonl
L=results/gen_locks
mkdir -p $L
task() {
  name=$1; shift
  if mkdir $L/$name 2>/dev/null; then
    echo "TASK $name start $(date)"
    "$@"; status=$?
    [ $status -eq 0 ] && touch $L/$name/done
    echo "TASK $name end $(date) status $status"
  else
    echo "TASK $name taken by another job"
  fi
}
for s in 0 1 2 3; do
  task qwen_$s    python followup_generator.py all --data $D $RUN_OPTS --split-hosts --model qwen3:14b --shard $s/4
  task mistral_$s python followup_generator.py all --data $D $RUN_OPTS --split-hosts --model mistral-small3.2:24b --shard $s/4
done
