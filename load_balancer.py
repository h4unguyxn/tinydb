"""
load_balancer.py
----------------
Cân bằng tải cho TinyDB Distributed.
Tự động phân phối yêu cầu insert đến các node đang hoạt động.
"""

from flask import Flask, request, jsonify
import requests
import itertools
from utils.network_check import check_all_nodes
from utils.logger import log_info, log_error
from node.config import NODES

app = Flask(__name__)

# Khởi tạo iterator để phân phối vòng tròn
node_cycle = itertools.cycle(NODES)

@app.route('/insert', methods=['POST'])
def insert_via_balancer():
    data = request.get_json()

    # Kiểm tra node nào đang hoạt động
    alive_nodes = check_all_nodes(NODES)
    if not alive_nodes:
        log_error("Không có node nào hoạt động!")
        return jsonify({"error": "No active nodes"}), 500

    # Lấy node kế tiếp trong vòng tròn
    target_node = next(node_cycle)

    # Nếu node được chọn không hoạt động, chọn node tiếp theo
    while target_node not in alive_nodes:
        target_node = next(node_cycle)

    try:
        log_info(f"Gửi yêu cầu INSERT đến {target_node}")
        resp = requests.post(f"{target_node}/insert", json=data, timeout=3)
        return jsonify({
            "status": "sent_to_node",
            "target": target_node,
            "response": resp.json()
        }), 200
    except Exception as e:
        log_error(f"Lỗi khi gửi request đến {target_node}: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/status', methods=['GET'])
def get_status():
    """
    Trả về danh sách các node còn sống.
    """
    alive = check_all_nodes(NODES)
    return jsonify({"alive_nodes": alive, "total": len(alive)})

if __name__ == '__main__':
    print("Load Balancer đang chạy tại http://127.0.0.1:4000")
    app.run(port=4000)
