"""Run the Odoo sync on a fixed schedule. This is the scheduler container's main program.

Each run is a separate process, so one bad run (an error, a memory leak) can never take
the scheduler down with it. The sync itself logs, records the run and sends alerts.
Interval: ETL_INTERVAL_MINUTES (default 15). The first run starts straight away.
"""
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

INTERVAL = float(os.environ.get("ETL_INTERVAL_MINUTES", "15")) * 60
SYNC = [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sync_odoo.py")]


def main():
    print(f"scheduler started: every {INTERVAL / 60:g} min", flush=True)
    while True:
        started = time.monotonic()
        code = subprocess.run(SYNC).returncode          # the sync prints and logs its own result
        if code != 0:
            print(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S}Z run exited with code {code}",
                  flush=True)
        # Wait out the rest of the interval: runs start every 15 min, not 15 min after the last one ended.
        time.sleep(max(0.0, INTERVAL - (time.monotonic() - started)))


if __name__ == "__main__":
    main()
