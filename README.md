# Python URL Monitor

A simple URL health check script I wrote to monitor whether services are up or down. It checks a list of URLs every 60 seconds and logs the result with a timestamp.

I use something similar at work to do quick checks on internal services before and after deployments.

## What it does

- Checks each URL in the list for a 200 response
- Prints OK, WARNING, TIMEOUT, or DOWN for each URL
- Shows a summary at the end of each check
- Repeats every 60 seconds automatically

## How to run it

```bash
# clone the repo
git clone https://github.com/harsha-cpu/python-url-monitor.git
cd python-url-monitor

# install dependency
pip install requests

# run it
python health_check.py
```

## Sample output

```
--- Health Check Started at 2024-11-01 10:30:00 ---

[2024-11-01 10:30:01] OK — https://google.com is up (status 200)
[2024-11-01 10:30:02] OK — https://github.com is up (status 200)
[2024-11-01 10:30:03] DOWN — https://aws.amazon.com is not reachable

⚠️  1 service(s) are DOWN:
   - https://aws.amazon.com

Next check in 60 seconds...
```

## How to add your own URLs

Open `health_check.py` and edit the URLS list at the top:

```python
URLS = [
    "https://your-service.com",
    "https://your-api.com/health",
    "https://another-service.com"
]
```

## Why I built this

At work we use Prometheus and Grafana for monitoring, but sometimes you just need a quick script to check if something is reachable without setting up a full monitoring stack. This script is useful during deployments or incident checks when you want fast feedback.

---

— Harish
