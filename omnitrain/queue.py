import time
from rich.console import Console

console = Console()

class JobQueue:
    def __init__(self):
        self.queue = []

    def submit(self, experiment):
        self.queue.append(experiment)
        console.print(f"[green]Job submitted to queue:[/] {experiment.name}")

    def run_next(self, cluster_manager):
        if not self.queue:
            return
        
        job = self.queue.pop(0)
        node = cluster_manager.get_available_node()
        console.print(f"[blue]Dispatching job {job.name} to node {node.ip}[/]")
        
        # In a real implementation, we'd run the docker container via SSH here
        node.execute(f"docker run --gpus all {job.docker_image} python run.py")
        job.status = "RUNNING"
