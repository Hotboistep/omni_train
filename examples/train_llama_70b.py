"""
OmniTrain Example: Llama 70B Fine-Tuning
This script demonstrates how to define a massive LLM training job
using pure Python, avoiding complex YAML configuration files.
"""

import os
import argparse
from omnitrain.experiment import Experiment
from omnitrain.queue import JobQueue
from omnitrain.cluster import ClusterManager
from dotenv import load_dotenv

load_dotenv()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--queue-only', action='store_true', help='Only submit to queue without waiting for nodes')
    args = parser.parse_args()

    # Define the experiment
    exp = Experiment(
        name="llama_70b_alpaca_finetune",
        image="pytorch/pytorch:2.1.0-cuda12.1-cudnn8-runtime" # specific docker image
    )

    # Set parameters via python dict rather than massive yaml
    exp.set_params(
        model_name_or_path="meta-llama/Llama-2-70b-hf",
        dataset_name="tatsu-lab/alpaca",
        learning_rate=2e-5,
        per_device_train_batch_size=4,
        gradient_accumulation_steps=8,
        num_train_epochs=3,
        fp16=True,
        fsdp="full_shard auto_wrap", # PyTorch Fully Sharded Data Parallel
    )

    # Initialize the queue
    queue = JobQueue()
    
    # Submit the experiment
    exp.launch(queue)

    if not args.queue_only:
        # Load cluster configuration
        ips = os.getenv('NODE_IPS', '').split(',')
        user = os.getenv('NODE_USER', 'ubuntu')
        key_path = os.getenv('SSH_KEY_PATH', '~/.ssh/id_rsa')
        
        if not ips or ips == ['']:
            print("Please configure NODE_IPS in .env to run on the cluster.")
            return

        cluster = ClusterManager(ips=ips, user=user, key_path=key_path)
        
        # Dispatch the job
        queue.run_next(cluster)
    else:
        print("Experiment queued successfully via CI/CD pipeline.")

if __name__ == "__main__":
    main()
