#!/bin/bash
# OmniTrain Node Setup Script
# Run this on a fresh Ubuntu server to prepare it for OmniTrain jobs.

set -e

echo "Updating system..."
sudo apt-get update && sudo apt-get upgrade -y

echo "Installing Docker..."
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

echo "Installing NVIDIA Drivers and CUDA Toolkit..."
sudo apt-get install -y nvidia-driver-535
sudo apt-get install -y nvidia-utils-535

echo "Installing NVIDIA Container Toolkit..."
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | sudo tee /etc/apt/sources.list.d/nvidia-docker.list
sudo apt-get update
sudo apt-get install -y nvidia-docker2

echo "Restarting Docker..."
sudo systemctl restart docker

echo "Setup complete! Please log out and log back in for docker group changes to take effect."
echo "You can verify the installation with: docker run --rm --gpus all ubuntu nvidia-smi"
