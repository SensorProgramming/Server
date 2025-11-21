import time
import requests

BASE_LOCAL = "http://localhost:8000"
BASE_CLOUD = "http://15.165.212.56:8000"

while True:
    try:
        fullness = requests.get(f"{BASE_LOCAL}/trash/fullness", timeout=3).json()
        lid = requests.get(f"{BASE_LOCAL}/lid/status", timeout=3).json()

        payload = {
            "lid_open": lid["lid_open"],
            "is_full": fullness["is_full"],
            "case": fullness["case"],
            "full_by_volume": fullness["full_by_volume"],
            "full_by_weight": fullness["full_by_weight"],
            "near_full_by_volume": fullness["near_full_by_volume"],
            "distance_cm": fullness["distance_cm"],
            "weight_kg": fullness["weight_kg"],
            "device_id": "trashcan-001",
        }

        res = requests.post(f"{BASE_CLOUD}/ingest/status", json=payload, timeout=3)
        print("[OK]", res.status_code, res.json())

    except Exception as e:
        print("[ERROR]", e)


    time.sleep(10)
