#!/usr/bin/env bash
# Self-host the NIM on a Linux GPU machine. Usage: ./scripts/run_nim.sh [all|device=0]
set -euo pipefail
: "${NVIDIA_API_KEY:?Set NVIDIA_API_KEY first}"
GPUS="${1:-all}"
CACHE="${LOCAL_NIM_CACHE:-$HOME/.cache/nim}"
nvidia-smi
echo "$NVIDIA_API_KEY" | docker login nvcr.io --username '$oauthtoken' --password-stdin
mkdir -p "$CACHE" && chmod -R a+w "$CACHE"
if [ "$GPUS" != "all" ]; then GPUS="\"$GPUS\""; fi
docker run -it --rm --gpus "$GPUS" --shm-size=16GB \
  -v "$CACHE:/opt/nim/.cache" -p 8000:8000 \
  nvcr.io/nim/nvidia/nemotron-3.5-lightning-30b-a3b:latest
