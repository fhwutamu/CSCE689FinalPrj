# Work through the other-generator follow-up on the test set. Several GPU jobs
# can run this script at once: a task is taken by creating its lock folder, so
# each task runs in exactly one job. A task is one quarter of the test items
# for one system model; followup_generator.py writes each to its own folder.
#
# With MODEL_PROMPTS=1 each model runs with its own prompts (prompts/<model>.json,
# written by prompt_tune.py) and the tasks are tracked separately. A model for
# which prompt_tune.py kept the original prompts is skipped: its run exists.
#
# With UNLOAD=1 the servers of the system model (the first half of the hosts, see
# --split-hosts) are emptied before each task. This is needed on GPUs that cannot
# hold two models (V100, 32 GB): a model left loaded by the job script or by the
# previous task would otherwise push part of the next one to the CPU.
D=../enronqa_build/out/test.jsonl
L=results/gen${MODEL_PROMPTS:+p}_locks
mkdir -p $L
unload() {
  [ -n "$UNLOAD" ] || return 0
  IFS=, read -ra H <<< "$(echo "$RUN_OPTS" | sed 's/.*--host \([^ ]*\).*/\1/')"
  for h in "${H[@]:0:$((${#H[@]} / 2))}"; do
    for m in $(curl -s -m 20 $h/api/ps | python -c "import json, sys
print(' '.join(x['name'] for x in json.load(sys.stdin).get('models', [])))"); do
      curl -s -m 60 $h/api/generate -d "{\"model\": \"$m\", \"keep_alive\": 0}" > /dev/null
      echo "unloaded $m from $h"
    done
  done
}
task() {
  name=$1; shift
  if mkdir $L/$name 2>/dev/null; then
    echo "TASK $name start $(date)"
    unload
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
# The model of the main run with the prompts chosen for it by the same procedure
# (only with MODEL_PROMPTS=1: with the original prompts this is the main run itself).
if [ -n "$MODEL_PROMPTS" ]; then
  for s in 0 1 2 3; do
    run gemma gemma4:12b-it-q8_0 gemma4-12b-it-q8-0 $s
  done
fi
