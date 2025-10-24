import sys
import os
from flask import Flask, request, jsonify
from tinydb import TinyDB

# 🔹 Thêm đường dẫn gốc của dự án vào sys.path để import replication
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from replication.replicator import replicate_to_nodes
from node.config import NODES  # 🔹 danh sách các node

app = Flask(__name__)
db = TinyDB(os.path.join(BASE_DIR, 'node', 'db.json'))

@app.route('/insert', methods=['POST'])
def insert_data():
    data = request.get_json()

    # 🔹 Kiểm tra trùng lặp trước khi insert
    if data not in db.all():
        db.insert(data)

        # 🔹 Xác định node hiện tại
        port = int(sys.argv[1])
        current_node = f"http://localhost:{port}"

        # 🔹 Chỉ replicate đến node khác
        other_nodes = [n for n in NODES if n != current_node]
        replicate_to_nodes(data, other_nodes)

    return jsonify({"status": "inserted", "data": data}), 200

@app.route('/replicate', methods=['POST'])
def replicate_data():
    data = request.get_json()
    # 🔹 Chỉ insert nếu dữ liệu chưa tồn tại
    if data not in db.all():
        db.insert(data)
    return jsonify({"status": "replicated", "data": data}), 200

@app.route('/data', methods=['GET'])
def get_data():
    return jsonify(db.all())

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python node.py <port>")
        exit(1)
    port = int(sys.argv[1])
    app.run(port=port)
