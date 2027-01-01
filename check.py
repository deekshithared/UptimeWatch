import json
import os
import sys
import time
from datetime import datetime

import requests


def check_site(url):
    start = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)
        elapsed = (time.perf_counter() - start) * 1000
        code = response.status_code
        status = "UP" if code < 400 else "DOWN"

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
        return [line.strip() for line in file if line.strip()]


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


def send_discord_alert(down_sites):
    webhook_url = os.getenv("DISCORD_WEBHOOK")

    if not webhook_url or not down_sites:
        return

    message = "🚨 UptimeWatch Alert!\nWebsites DOWN:\n"
    message += "\n".join(down_sites)

    try:
        response = requests.post(
            webhook_url,
            json={"content": message},
            timeout=10
        )
        response.raise_for_status()
        print("Discord alert sent successfully!")

    except requests.exceptions.RequestException as error:
        print(f"Discord alert failed: {error}")


def main():
    sites = load_sites()
    results = []
    down_sites = []

    print("UPTIMEWATCH - Website Monitor")
    print("-" * 80)
    print(f"{'Website':40} {'Status':8} {'Code':8} {'Time (ms)'}")
    print("-" * 80)

    for site in sites:
        result = check_site(site)
        results.append(result)

        print(
            f"{result['site']:40} "
            f"{result['status']:8} "
            f"{result['code']!s:8} "
            f"{result['time_ms']:.2f}"
        )

        if result["status"] == "DOWN":
            down_sites.append(site)

    print("-" * 80)

    save_history(results)

    previous_down = set()

    try:
        with open("results/previous_down.json", "r") as file:
            previous_down = set(json.load(file))
    except (FileNotFoundError, json.JSONDecodeError):
        pass

    new_down = [site for site in down_sites if site not in previous_down]

    if new_down:
        send_discord_alert(new_down)

    os.makedirs("results", exist_ok=True)
    with open("results/previous_down.json", "w") as file:
        json.dump(down_sites, file, indent=4)

    return 1 if down_sites else 0


if __name__ == "__main__":
    sys.exit(main())