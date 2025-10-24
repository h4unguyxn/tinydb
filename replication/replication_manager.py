import requests
from utils.logger import log_info, log_error

class ReplicationManager:
    def __init__(self, nodes):
        self.nodes = nodes

    def check_node_status(self):
        """
        Kiểm tra tình trạng các node (online / offline).
        """
        active_nodes = []
        for node in self.nodes:
            try:
                response = requests.get(f"{node}/data", timeout=2)
                if response.status_code == 200:
                    active_nodes.append(node)
                    log_info(f"Node active: {node}")
                else:
                    log_error(f"Node not responding properly: {node}")
            except Exception:
                log_error(f"Node offline: {node}")
        return active_nodes

    def synchronize(self, data):
        """
        Gửi dữ liệu đến tất cả node đang hoạt động.
        """
        active_nodes = self.check_node_status()
        for node in active_nodes:
            try:
                requests.post(f"{node}/replicate", json=data, timeout=3)
                log_info(f"Synced to {node}")
            except Exception as e:
                log_error(f"Failed to sync to {node}: {e}")
