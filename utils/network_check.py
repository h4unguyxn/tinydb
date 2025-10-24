import requests
from utils.logger import log_info, log_error

def check_node_alive(node_url):
    """
    Gửi yêu cầu GET đến node để xem node có phản hồi không.
    """
    try:
        response = requests.get(f"{node_url}/data", timeout=2)
        if response.status_code == 200:
            log_info(f"Node {node_url} đang hoạt động.")
            return True
        else:
            log_error(f"Node {node_url} phản hồi lỗi: {response.status_code}")
            return False
    except Exception as e:
        log_error(f"Node {node_url} không phản hồi: {e}")
        return False

def check_all_nodes(nodes):
    """
    Kiểm tra toàn bộ danh sách node, trả về danh sách node còn sống.
    """
    alive = []
    for node in nodes:
        if check_node_alive(node):
            alive.append(node)
    return alive
