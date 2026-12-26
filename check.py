import requests
import time
import sys
import os
import json
from datetime import datetime


def check_site(url):
    start = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)
        elapsed = (time.perf_counter() - start) * 1000
        code = response.status_code

        if code < 400:
            status = "UP"
        else:
            status = "DOWN"

    except requests.exceptions.RequestException:
        status = "DOWN"
        code = "N/A"
        elapsed = (time.perf_counter() - start) * 1000

    return {
        "site": url,
        "status": status,
        "code": code,
        "time_ms": round(elapsed, 2)
    }


def load_sites(filename="sites.txt"):
    with open(filename, "r") as file:
        sites = [
            line.strip()
            for line in file
            if line.strip()
        ]

    return sites


def save_history(results, history_file="results/history.json"):
    os.makedirs(os.path.dirname(history_file) or ".", exist_ok=True)

    try:
        with open(history_file, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append({
        "time": datetime.now().isoformat(),
        "results": results
    })

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)

    print("Results saved successfully!")


def main():
    sites = load_sites()
    results = []

    print("UPTIMEWATCH - Website Monitor")
    print("-" * 80)
    print(f"{'Website':40} {'Status':8} {'Code':8} {'Time (ms)'}")
    print("-" * 80)

    any_down = False

    for site in sites:
        result = check_site(site)
        results.append(result)

        print(
            f"{result['site']:40} "
            f"{result['status']:8} "
            f"{str(result['code']):8} "
            f"{result['time_ms']:.2f}"
        )

        if result["status"] == "DOWN":
            any_down = True

    print("-" * 80)

    save_history(results)

    return 1 if any_down else 0


if __name__ == "__main__":
    sys.exit(main())