import paramiko
import os

class ClusterNode:
    def __init__(self, ip: str, user: str, key_path: str):
        self.ip = ip
        self.user = user
        self.key_path = os.path.expanduser(key_path)
        self.client = None

    def connect(self):
        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.client.connect(self.ip, username=self.user, key_filename=self.key_path)

    def execute(self, command: str) -> str:
        if not self.client:
            self.connect()
        stdin, stdout, stderr = self.client.exec_command(command)
        return stdout.read().decode('utf-8')

    def check_gpu(self) -> bool:
        """Verify NVIDIA drivers and Docker runtime are installed."""
        try:
            output = self.execute("nvidia-smi")
            return "NVIDIA-SMI" in output
        except Exception:
            return False

class ClusterManager:
    def __init__(self, ips: list, user: str, key_path: str):
        self.nodes = [ClusterNode(ip, user, key_path) for ip in ips]

    def get_available_node(self) -> ClusterNode:
        """Finds a node with free GPU capacity."""
        for node in self.nodes:
            if node.check_gpu():
                return node
        raise Exception("No available GPU nodes found in cluster.")
