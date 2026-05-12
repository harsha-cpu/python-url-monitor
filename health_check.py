import requests
import smtplib
import time
from datetime import datetime

# list of URLs to monitor
URLS = [
    "https://google.com",
    "https://github.com",
    "https://aws.amazon.com"
]

def check_url(url):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print(f"[{datetime.now()}] OK — {url} is up (status {response.status_code})")
            return True
        else:
            print(f"[{datetime.now()}] WARNING — {url} returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"[{datetime.now()}] DOWN — {url} is not reachable")
        return False
    except requests.exceptions.Timeout:
        print(f"[{datetime.now()}] TIMEOUT — {url} took too long to respond")
        return False

def run_checks():
    print(f"\n--- Health Check Started at {datetime.now()} ---\n")
    results = {}
    for url in URLS:
        results[url] = check_url(url)
    
    down = [url for url, status in results.items() if not status]
    
    if down:
        print(f"\n⚠️  {len(down)} service(s) are DOWN:")
        for url in down:
            print(f"   - {url}")
    else:
        print(f"\n✅ All {len(URLS)} services are UP")
    
    return results

if __name__ == "__main__":
    # run check every 60 seconds
    while True:
        run_checks()
        print("\nNext check in 60 seconds...\n")
        time.sleep(60)
