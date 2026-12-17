import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

files = list(Path("results").glob("*/metrics.csv"))

data = []

for file in files:
    df = pd.read_csv(file)
    data.append(df)

combined = pd.concat(data, ignore_index=True)

average = combined.groupby("minute").mean(numeric_only=True)

average.to_csv("results/averages.csv")

fig, axes = plt.subplots(4, 1, figsize=(10, 12))

average[["uploaded", "Invocations"]].plot(ax=axes[0])
axes[0].set_title("Workload and invocations")

average["ConcurrentExecutions"].plot(ax=axes[1])
axes[1].set_title("Concurrent executions")

average["Duration"].plot(ax=axes[2])
axes[2].set_title("Average processing duration (ms)")

average[["Errors", "Throttles"]].plot(ax=axes[3])
axes[3].set_title("Errors and throttles")

plt.tight_layout()
plt.savefig("results/scalability.png")
plt.show()