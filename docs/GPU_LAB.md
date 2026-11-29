# GPU lab (not yet run)

Needs a Linux machine with an NVIDIA GPU, Docker and the NVIDIA Container Toolkit.
A Mac cannot run these steps. Stop rented machines when finished.

## 1. Self-hosted NIM
Check the model's GPU requirements first, then:

    export NVIDIA_API_KEY=...
    ./scripts/run_nim.sh            # all GPUs
    ./scripts/run_nim.sh device=0   # one GPU

In a second terminal:

    python scripts/benchmark.py --model nvidia/nemotron-3.5-lightning-30b-a3b --label NIM

## 2. BF16, FP8 and NVFP4 with TensorRT-LLM
Pick a model TensorRT-LLM supports that has all three checkpoints.
Inside the TensorRT-LLM container, serve one at a time:

    trtllm-serve <model-or-checkpoint>

Then benchmark it (use the model name the server reports at /v1/models):

    python scripts/benchmark.py --model <name> --label FP8

Note GPU memory from `nvidia-smi`. Server settings affect memory use, so keep them the same.
The benchmark sends one request at a time; it does not measure throughput under load.

## 3. Triton
Start from the `llmapi` example in the TensorRT-LLM repository and follow the
README for your release.

## Results

| Precision | Time to first token | Output speed | GPU memory | Accuracy |
| --- | --- | --- | --- | --- |
| BF16 | | | | |
| FP8 | | | | |
| NVFP4 | | | | |
