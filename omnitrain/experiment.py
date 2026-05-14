from .queue import JobQueue

class Experiment:
    def __init__(self, name: str, image: str = "pytorch/pytorch:2.0.1-cuda11.7-cudnn8-runtime"):
        self.name = name
        self.docker_image = image
        self.hyperparameters = {}
        self.status = "PENDING"

    def set_params(self, **kwargs):
        self.hyperparameters.update(kwargs)

    def launch(self, queue: JobQueue):
        """Submit the experiment to the OmniTrain queue."""
        queue.submit(self)
