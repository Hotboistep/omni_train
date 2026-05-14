# OmniTrain

OmniTrain is a Python framework designed to make training Large Language Models (like Llama 70B) across multiple GPU servers painless. It abstracts away "environment hell" by automatically managing Docker, NVIDIA drivers, and dependencies on your cluster.

It replaces massive config files with pure Python scripts for defining experiments and provides native CI/CD integration, allowing you to push training code to GitHub and automatically deploy and queue the job across your SSH-accessible Ubuntu nodes.

## Features
- **Pure Python Experiments**: Define your PyTorch training runs in simple Python scripts.
- **Node Orchestration**: Automatically sets up fresh Ubuntu servers with `nvidia-docker` and necessary drivers.
- **Job Queueing**: Handles cluster capacity, queueing your runs and executing them when GPUs free up.
- **CI/CD Native**: Includes GitHub Actions for deploying experiments immediately upon pushing code.

## Getting Started

### 1. Prerequisites
- SSH access to one or more Ubuntu servers with GPUs.
- Python 3.10+ locally.

### 2. Node Setup
To prepare a fresh Ubuntu node for training (installs Docker & NVIDIA toolkit):
```bash
bash scripts/setup_node.sh
```

### 3. Running an Experiment
Instead of massive YAMLs, just define your run in Python:
```bash
python examples/train_llama_70b.py
```

### 4. CI/CD Pipeline
Configure the following secrets in your GitHub repository to enable automatic deployment and training when you push to `main`:
- `SSH_PRIVATE_KEY`
- `NODE_IP`
- `NODE_USER` (usually `ubuntu`)
