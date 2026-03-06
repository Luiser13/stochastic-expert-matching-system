"""
Runs all experiment tasks sequentially. Skips to next if one fails.
"""

import subprocess
import sys
import time
import os

tasks = [
    ("Task 4a", "task_4a.py"),
    ("Task 4b", "task_4b.py"),
    ("Task 4c", "task_4c.py"),
    ("Task 4e", "task_4e.py"),
]

if __name__ == '__main__':
    experiments_dir = os.path.dirname(os.path.abspath(__file__))
    total_start = time.time()

    for name, filename in tasks:
        filepath = os.path.join(experiments_dir, filename)
        print(f"\n{'='*60}")
        print(f"Starting {name} ({filename})")
        print(f"{'='*60}\n")

        start = time.time()
        try:
            result = subprocess.run(
                [sys.executable, filepath],
                timeout=7200  # 2 hour timeout per task
            )
            elapsed = time.time() - start
            if result.returncode == 0:
                print(f"\n✓ {name} completed in {int(elapsed//60)}m {int(elapsed%60)}s")
            else:
                print(f"\n✗ {name} failed (exit code {result.returncode}), skipping...")
        except subprocess.TimeoutExpired:
            print(f"\n✗ {name} timed out after 2 hours, skipping...")
        except Exception as e:
            print(f"\n✗ {name} error: {e}, skipping...")

    total = time.time() - total_start
    print(f"\n{'='*60}")
    print(f"All done. Total time: {int(total//60)}m {int(total%60)}s")
    print(f"{'='*60}")