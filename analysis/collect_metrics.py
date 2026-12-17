import boto3
import pandas as pd
from pathlib import Path
from datetime import timedelta

cloudwatch_instance = boto3.client("cloudwatch", region_name="us-east-1")

function_name = "Grp8ImgProcessorFunc"

metrics = {
    "ConcurrentExecutions": "Maximum",
    "Invocations": "Sum",
    "Duration": "Average",
    "Errors": "Sum",
    "Throttles": "Sum"
}

run_id = input("Enter experiment ID: ")
folder = Path("results") / run_id

df = pd.read_csv(folder / "workload.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

start_time = df["timestamp"].min()
end_time = df["timestamp"].max() + timedelta(minutes=1)

for metric, statistic in metrics.items():

    response = cloudwatch_instance.get_metric_statistics(
        Namespace="AWS/Lambda",
        MetricName=metric,
        Dimensions=[
            {"Name": "FunctionName", "Value": function_name}
        ],
        StartTime=start_time.to_pydatetime(),
        EndTime=end_time.to_pydatetime(),
        Period=60,
        Statistics=[statistic]
    )

    values = {}

    for point in response["Datapoints"]:
        values[point["Timestamp"]] = point[statistic]

    df[metric] = df["timestamp"].map(values)

df.to_csv(folder / "metrics.csv", index=False)

print("Metrics saved")