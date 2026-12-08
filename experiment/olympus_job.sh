#!/bin/bash
# Run experiment stages on an Olympus GPU node. One Ollama server is started
# per allocated GPU; run.py spreads its workers across them.
#
#   sbatch --gres=gpu:a100:1 olympus_job.sh 'python run.py clean --data ../enronqa_build/out/dev.jsonl $RUN_OPTS'
#   sbatch --gres=gpu:a100:4 olympus_job.sh 'python run.py attack --data ../enronqa_build/out/test.jsonl $RUN_OPTS'
#
# Several commands can be chained with && inside the quotes. $RUN_OPTS expands
# to the --model, --host and --workers options that match this allocation.
#SBATCH --job-name=csce689
#SBATCH --partition=gpu-research
#SBATCH --qos=olympus-research-gpu
#SBATCH --gres=gpu:a100:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=12:00:00
#SBATCH --output=/mnt/shared-scratch/Hu_J/fhwu/_course/CSCE689/logs/%x-%j.out

P=/mnt/shared-scratch/Hu_J/fhwu/_course/CSCE689
MODEL=${MODEL:-gemma4:12b-it-q8_0}
PARALLEL=${PARALLEL:-4}                 # concurrent requests per GPU
export PATH=/mnt/shared-scratch/Hu_J/fhwu/tools/anaconda3/bin:$PATH
export OLLAMA_MODELS=$P/ollama_models OLLAMA_NUM_PARALLEL=$PARALLEL OLLAMA_KEEP_ALIVE=24h
export OLLAMA_CONTEXT_LENGTH=8192

echo "job $SLURM_JOB_ID on $(hostname), GPUs: $CUDA_VISIBLE_DEVICES"
nvidia-smi --query-gpu=index,name,memory.total,memory.used --format=csv

IFS=, read -ra GPUS <<< "$CUDA_VISIBLE_DEVICES"
BASE=$((20000 + SLURM_JOB_ID % 20000))
HOSTS=""
PIDS=()
for i in "${!GPUS[@]}"; do
    port=$((BASE + i))
    CUDA_VISIBLE_DEVICES=${GPUS[$i]} OLLAMA_HOST=127.0.0.1:$port \
        $P/ollama/bin/ollama serve > $P/logs/ollama-$SLURM_JOB_ID-gpu$i.log 2>&1 &
    PIDS+=($!)
    HOSTS="$HOSTS${HOSTS:+,}http://127.0.0.1:$port"
done
trap 'kill "${PIDS[@]}" 2>/dev/null' EXIT

for host in ${HOSTS//,/ }; do                 # wait for each server, then load the model
    for _ in $(seq 1 60); do curl -s -m 2 $host/api/version > /dev/null && break; sleep 1; done
    curl -s -m 600 $host/api/chat -d "{\"model\": \"$MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"ready?\"}], \"stream\": false, \"think\": false, \"options\": {\"num_predict\": 3}}" > /dev/null \
        || { echo "server at $host did not answer"; exit 1; }
done
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader

export RUN_OPTS="--model $MODEL --host $HOSTS --workers $((${#GPUS[@]} * PARALLEL))"
echo "RUN_OPTS: $RUN_OPTS"
cd $P/experiment
bash -c "$1"
status=$?
echo "finished with status $status at $(date)"
exit $status
