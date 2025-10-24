import requests
from utils.logger import log_info, log_error

def replicate_to_nodes(data, other_nodes):
    """
    Gửi dữ liệu đến các node khác để sao chép (replication).
    """
    for node in other_nodes:
        try:
            response = requests.post(f"{node}/replicate", json=data, timeout=3)
            if response.status_code == 200:
                log_info(f"Replicated to {node} successfully")
            else:
                log_error(f"Failed to replicate to {node}: {response.status_code}")
        except Exception as e:
            log_error(f"Error replicating to {node}: {e}")
