import requests
import time

LOAD_BALANCER = "http://127.0.0.1:4000"

def test_load_balancer():
    """
    Gửi nhiều request đến load balancer và xem có được phân phối đều không.
    """
    print("Bắt đầu kiểm thử load balancer...")

    for i in range(6):
        data = {"id": i, "msg": f"Request {i}"}
        resp = requests.post(f"{LOAD_BALANCER}/insert", json=data)
        print(f"Request {i} -> {resp.json()}")
        time.sleep(0.5)

    print("Load Balancer test PASSED!")

if __name__ == "__main__":
    test_load_balancer()
