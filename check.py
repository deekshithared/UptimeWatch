import requests
import sys
import time

any_down = False

with open("sites.txt", "r") as file:
    sites = file.read().splitlines()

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

sys.exit(1 if any_down else 0)