import os
import time

import requests


def main():
    url = os.getenv("KEEP_ALIVE_PING_URL")
    if not url:
        print("KEEP_ALIVE_PING_URL not configured; exiting.")
        return
    interval = int(os.getenv("KEEP_ALIVE_INTERVAL", "300"))
    while True:
        try:
            resp = requests.get(url, timeout=5)
            print("Keep-alive:", resp.status_code)
        except Exception as exc:
            print("Keep-alive failed:", exc)
        time.sleep(interval)


if __name__ == "__main__":
    main()
