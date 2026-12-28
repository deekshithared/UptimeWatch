import json
import os
import html
from datetime import datetime, timezone, timedelta

HISTORY_FILE = "results/history.json"
OUTPUT_DIR = "site"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "index.html")


def build_page():
    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)

    websites = {}

    now = datetime.now(timezone.utc)
    last_24_hours = now - timedelta(hours=24)

    for record in history:
        timestamp = datetime.fromisoformat(
            record["time"].replace("Z", "+00:00")
        )

        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(tzinfo=timezone.utc)

        for result in record.get("results", []):
            site = result["site"]

            if site not in websites:
                websites[site] = []

            websites[site].append({
                "status": result["status"],
                "time": timestamp
            })

    rows = ""

    for site, checks in websites.items():
        checks.sort(key=lambda x: x["time"])

        latest = checks[-1]
        status = latest["status"]

        recent_checks = [
            check for check in checks
            if check["time"] >= last_24_hours
        ]

        uptime = (
            sum(c["status"] == "UP" for c in recent_checks)
            / len(recent_checks) * 100
            if recent_checks else 0
        )

        color = "green" if status == "UP" else "red"

        rows += f"""
        <tr>
            <td>{html.escape(site)}</td>
            <td style="color:{color};font-weight:bold;">
                {html.escape(status)}
            </td>
            <td>{latest["time"].strftime("%Y-%m-%d %H:%M UTC")}</td>
            <td>{uptime:.2f}%</td>
        </tr>
        """

    page = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>UptimeWatch Status Page</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f0f4f8;
                text-align: center;
                padding: 30px;
            }}

            h1 {{
                color: #1e293b;
            }}

            table {{
                width: 95%;
                margin: 30px auto;
                border-collapse: collapse;
                background: white;
            }}

            th, td {{
                padding: 14px;
                border: 1px solid #ddd;
            }}

            th {{
                background: #1e293b;
                color: white;
            }}

            tr:nth-child(even) {{
                background: #f2f2f2;
            }}
        </style>
    </head>

    <body>
        <h1>UptimeWatch</h1>
        <h2>Public Website Status</h2>

        <p>Last updated: {now.strftime("%Y-%m-%d %H:%M UTC")}</p>

        <table>
            <tr>
                <th>Website</th>
                <th>Status</th>
                <th>Last Check</th>
                <th>Uptime (24 Hours)</th>
            </tr>

            {rows}
        </table>
    </body>
    </html>
    """

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(page)

    print("Status page created successfully!")
    print("Open site/index.html in your browser.")


if __name__ == "__main__":
    build_page()