import requests
import time

# Danh sách các node đang chạy
NODES = [
    "http://127.0.0.1:5000",
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002"
]

def test_replication():
    """
    Thử insert dữ liệu vào node[0], sau đó kiểm tra các node khác có dữ liệu đó không.
    """
    print("Bắt đầu kiểm thử replication...")

    data = {"name": "Alice"}
    insert_url = f"{NODES[0]}/insert"
    requests.post(insert_url, json=data)

    # Đợi một chút cho replication hoàn tất
    time.sleep(2)

    # Kiểm tra dữ liệu trên các node
    for node in NODES:
        resp = requests.get(f"{node}/data")
        print(f"Dữ liệu trên {node}: {resp.json()}")
        assert any(d.get("name") == "Alice" for d in resp.json())

    print("Replication test PASSED!")

if __name__ == "__main__":
    test_replication()
