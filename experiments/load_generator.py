import boto3
import time
import pandas as pd
from pathlib import Path
from datetime import datetime, timezone, timedelta
from concurrent.futures import ThreadPoolExecutor

s3_instance = boto3.client("s3", region_name="us-east-1")

bucket_name = "final-proj-input-grp9"
image_path = "images/sample.jpg"

phases = [
    ("Warm-up", 1),
    ("Ramp-up", 2),
    ("Ramp-up", 3),
    ("Steady", 3),
    ("Ramp-down", 2),
    ("Ramp-down", 1),
    ("Idle", 0)
]


def upload_image(image_name):
    s3_instance.upload_file(image_path, bucket_name, image_name)


def run_experiment():
    results = []
    image_number = 0

    # Start at the next full minute
    start = datetime.now(timezone.utc).replace(
        second=0, microsecond=0
    ) + timedelta(minutes=1)

    run_id = start.strftime("%Y%m%d_%H%M%S")

    time.sleep(max(0, (start - datetime.now(timezone.utc)).total_seconds()))

    with ThreadPoolExecutor(max_workers=10) as executor:
        for minute, (phase, rate) in enumerate(phases):

            phase_start = start + timedelta(minutes=minute)
            phase_end = phase_start + timedelta(minutes=1)
            uploaded = 0

            print(f"{phase}: {rate} images per second")

            while datetime.now(timezone.utc) < phase_end:
                batch_start = time.monotonic()
                names = []

                for i in range(rate):
                    image_number += 1
                    names.append(f"{run_id}_{image_number}.jpg")

                list(executor.map(upload_image, names))
                uploaded += len(names)

                time.sleep(max(0, 1 - (time.monotonic() - batch_start)))

            results.append({
                "minute": minute + 1,
                "timestamp": phase_start,
                "phase": phase,
                "target_per_second": rate,
                "uploaded": uploaded
            })

    folder = Path("results") / run_id
    folder.mkdir(parents=True)
    pd.DataFrame(results).to_csv(folder / "workload.csv", index=False)


if __name__ == "__main__":
    run_experiment()