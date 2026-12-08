# Work through the other-generator follow-up on the test set. Several GPU jobs
# can run this script at once: a task is taken by creating its lock folder, so
# each task runs in exactly one job. A task is one quarter of the test items
# for one system model; followup_generator.py writes each to its own folder.
#
# With MODEL_PROMPTS=1 each model runs with its own prompts (prompts/<model>.json,
# written by prompt_tune.py) and the tasks are tracked separately. A model for
# which prompt_tune.py kept the original prompts is skipped: its run exists.
D=../enronqa_build/out/test.jsonl
L=results/gen${MODEL_PROMPTS:+p}_locks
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
original() {                              # true if the file names the prompts of pipeline.py
  python -c "import json, sys; c = json.load(open(sys.argv[1])); sys.exit(
    (c['generator'], c['review_full'], c['review_quotes']) != ('g0', 'r0', 'r0'))" $1
}
run() {                                   # run <task name> <model> <prompt file name> <shard>
  if [ -n "$MODEL_PROMPTS" ] && original prompts/$3.json; then
    echo "TASK $1_$4 skipped: the original prompts were chosen for $2"; return
  fi
  task $1_$4 python followup_generator.py all --data $D $RUN_OPTS --split-hosts --model $2 \
    ${MODEL_PROMPTS:+--prompts prompts/$3.json} --shard $4/4
}
for s in 0 1 2 3; do
  run qwen    qwen3:14b            qwen3-14b            $s
  run mistral mistral-small3.2:24b mistral-small3-2-24b $s
done
