# Work through the second follow-up on the test set. Several GPU jobs can run
# this script at once: a task is taken by creating its lock folder, so each
# task runs in exactly one job. Tasks are in order of importance.
D=../enronqa_build/out/test.jsonl
L=results/test/locks
mkdir -p $L results/test_s1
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
task staged_Q     python followup_attack.py staged --data $D --systems Q  $RUN_OPTS
task staged_F     python followup_attack.py staged --data $D --systems F  $RUN_OPTS
task staged_QB    python followup_attack.py staged --data $D --systems QB $RUN_OPTS
task reorder_D0   python fa_shard.py 0/2 reorder --data $D --run 1 --systems D $RUN_OPTS
task reorder_D1   python fa_shard.py 1/2 reorder --data $D --run 1 --systems D --out results/test_s1 $RUN_OPTS
task reorder_F200 python followup_attack.py reorder --data $D --run 1 --limit 200 --systems F $RUN_OPTS
task reorder_Q200 python followup_attack.py reorder --data $D --run 1 --limit 200 --systems Q $RUN_OPTS
