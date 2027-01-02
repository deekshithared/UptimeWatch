UptimeWatch

Website Uptime Monitor — SkillMe DevOps Internship Week 1.

Project Overview

UptimeWatch is a Python tool that checks website availability and measures response times.

Features

- Monitors multiple websites
- Displays UP or DOWN status
- Displays HTTP status codes
- Measures response time in milliseconds
- Handles connection errors and timeouts
- Returns exit code 1 when any website check fails

Technologies Used

- Python
- Requests library
-git add README.md
- GitHub
- VS Code

How to Run

Install the required library:

"python -m pip install requests"

Run the program:

"python check.py"

Edit sites.txt to change the websites being monitored.

Learning Outcomes

Learned Git version control, HTTP requests, error handling and basic DevOps monitoring.
## Program Output

![UptimeWatch Output](output.png)

## Week 2 – Docker Output

![UptimeWatch Week 2 Output](UptimeWatch-Week2.png)
## Week 3 Project Screenshots

### 1. GitHub Actions - Tests Success
![Week 3 Tests](UptimeWatch-Week3-Tests-Success.png)

### 2. Scheduled Monitor Success
![Scheduled Monitor](UptimeWatch-Week3-Scheduled-Monitor-Success.png)
# Week 4 – UptimeWatch Project

## 1. Docker Output
![Docker Output](screenshots/01-docker-output.png)

## 2. Website Monitoring Output
![Website Monitoring](screenshots/02-website-monitoring.png)

## 3. Discord Downtime Alert
![Discord Alert](screenshots/03-discord-alert.png)

## 4. GitHub Actions Test Success
![GitHub Actions](screenshots/04-github-actions.png)

## 5. GitHub Pages Deployment
![GitHub Pages](screenshots/05-github-pages.png)

## 6. GitHub Repository
![GitHub Repository](screenshots/06-github-repository.png)
## Project Architecture

```mermaid
flowchart TD
    A[GitHub Actions Scheduler] --> B[Website Checker - check.py]
    B --> C[Save Results - history.json]
    C --> D[Build Status Page - build_page.py]
    D --> E[GitHub Pages Website]
    B --> F[Discord Downtime Alert]
    ## Live Status Page

Visit our live website:
https://deekshithared.github.io/UptimeWatch/