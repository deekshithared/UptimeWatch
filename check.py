import requests
import sys
import time

any_down = False

with open("sites.txt", "r") as file:
    sites = list(dict.fromkeys(file.read().splitlines()))

print("UPTIMEWATCH - Website Monitor")
print("-" * 80)
print(f"{'Website':40} {'Status':8} {'Code':8} {'Time (ms)'}")
print("-" * 80)

for site in sites:
    if not site.strip():
        continue

    start = time.perf_counter()

    try:
        response = requests.get(site, timeout=5)
        elapsed = (time.perf_counter() - start) * 1000
        code = response.status_code

        if code < 400:
            status = "UP"
        else:
            status = "DOWN"
            any_down = True

    except requests.exceptions.RequestException:
        status = "DOWN"
        code = "N/A"
        elapsed = (time.perf_counter() - start) * 1000
        any_down = True

    print(f"{site:40} {status:8} {code!s:8} {elapsed:.2f}")

print("-" * 80)

import os
import json
from datetime import datetime

os.makedirs("results", exist_ok=True)

history_file = "results/history.json"

try:
    with open(history_file, "r") as file:
        history = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    history = []

history.append({
    "time": datetime.now().isoformat(),
    "message": "Website monitoring completed"
})

with open(history_file, "w") as file:
    json.dump(history, file, indent=4)

print("Results saved successfully!")

sys.exit(1 if any_down else 0)