
import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load validated dataset
file_path = project_folder / "Dataset" / "Processed Data" / "cloud_dataset_validated.csv"

df = pd.read_csv(file_path)

# Display basic dataset information
print("\n--- CLOUD COST ANALYSIS ---")

print("Total Records:", len(df))
print("Total Cloud Cost:", round(df["cost"].sum(), 4))

print("\n--- COST BY CLOUD PROVIDER ---")

provider_cost = df.groupby("cloud_provider")["cost"].sum()

print(provider_cost)

print("\n--- AVERAGE COST BY CLOUD PROVIDER ---")

average_cost = df.groupby("cloud_provider")["cost"].mean()

print(average_cost.round(4))

print("\n--- COST COMPARISON ---")

cost_comparison = df.groupby("cloud_provider").agg(
    Total_Cost=("cost", "sum"),
    Average_Cost=("cost", "mean"),
    Minimum_Cost=("cost", "min"),
    Maximum_Cost=("cost", "max")
).round(4)

print(cost_comparison)

print("\n--- COST BY REGION ---")

region_cost = df.groupby("region").agg(
    Total_Cost=("cost", "sum"),
    Average_Cost=("cost", "mean")
).round(4)

print(region_cost)

print("\n--- RESOURCE UTILIZATION BY CLOUD PROVIDER ---")

resource_analysis = df.groupby("cloud_provider").agg(
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(2)

print(resource_analysis)

print("\n--- TOP 10 HIGHEST COST RECORDS ---")

top_cost_records = df.nlargest(10, "cost")

print(
    top_cost_records[
        ["cloud_provider", "region", "vm_type", "cpu_usage", "memory_usage", "cost"]
    ]
)

print("\n--- CPU USAGE VS CLOUD COST ---")

cpu_cost_analysis = df.groupby("cloud_provider").agg(
    Average_CPU=("cpu_usage", "mean"),
    Average_Cost=("cost", "mean")
).round(4)

print(cpu_cost_analysis)

correlation = df["cpu_usage"].corr(df["cost"])

print("\nCPU and Cost Correlation:", round(correlation, 4))

print("\n--- MEMORY USAGE VS CLOUD COST ---")

memory_cost_correlation = df["memory_usage"].corr(df["cost"])

print(
    "Memory and Cost Correlation:",
    round(memory_cost_correlation, 4)
)

print("\n--- CLOUD PROVIDER COST RANKING ---")

provider_ranking = (
    df.groupby("cloud_provider")["cost"]
    .sum()
    .sort_values(ascending=False)
)

print(provider_ranking)

print("\nHighest Cost Provider:", provider_ranking.index[0])
print("Lowest Cost Provider:", provider_ranking.index[-1])

import matplotlib.pyplot as plt

print("\n--- CLOUD PROVIDER COST CHART ---")

provider_cost = df.groupby("cloud_provider")["cost"].sum()

plt.figure(figsize=(8, 5))

provider_cost.plot(kind="bar")

plt.title("Total Cloud Cost by Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Total Cost")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data" / "cloud_provider_cost_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- AVERAGE CPU USAGE CHART ---")

average_cpu = df.groupby("cloud_provider")["cpu_usage"].mean()

plt.figure(figsize=(8, 5))

average_cpu.plot(kind="bar")

plt.title("Average CPU Usage by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average CPU Usage (%)")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data" / "average_cpu_usage_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- AVERAGE MEMORY USAGE CHART ---")

average_memory = df.groupby("cloud_provider")["memory_usage"].mean()

plt.figure(figsize=(8, 5))

average_memory.plot(kind="bar")

plt.title("Average Memory Usage by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Memory Usage (%)")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data" / "average_memory_usage_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- RESOURCE UTILIZATION CHART ---")

resource_comparison = df.groupby("cloud_provider").agg(
    CPU=("cpu_usage", "mean"),
    Memory=("memory_usage", "mean"),
    Utilization=("utilization", "mean")
)

resource_comparison.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Resource Utilization by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Usage (%)")
plt.xticks(rotation=0)
plt.legend(title="Resource")
plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data" / "resource_utilization_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- GENERATING EDA SUMMARY REPORT ---")

report_path = (
    project_folder / "Dataset" / "Processed Data" / "eda_summary_report.txt"
)

with open(report_path, "w") as report:

    report.write("FINOPSFLOW - EXPLORATORY DATA ANALYSIS REPORT\n")
    report.write("=" * 50 + "\n\n")

    report.write(f"Total Records: {len(df)}\n")
    report.write(f"Total Columns: {len(df.columns)}\n")
    report.write(f"Total Cloud Cost: {df['cost'].sum():.4f}\n\n")

    report.write("COST BY CLOUD PROVIDER\n")
    report.write("-" * 30 + "\n")
    report.write(provider_cost.to_string())
    report.write("\n\n")

    report.write("RESOURCE UTILIZATION BY PROVIDER\n")
    report.write("-" * 30 + "\n")
    report.write(resource_comparison.round(2).to_string())
    report.write("\n\n")

    report.write("TOP 10 HIGHEST COST RECORDS\n")
    report.write("-" * 30 + "\n")
    report.write(top_cost_records.to_string(index=False))

print("EDA Summary Report created successfully!")

print("\n--- CLOUD COST DISTRIBUTION ---")

plt.figure(figsize=(8, 5))

plt.hist(df["cost"], bins=20, edgecolor="black")

plt.title("Distribution of Cloud Costs")
plt.xlabel("Cloud Cost")
plt.ylabel("Number of Records")

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data" / "cloud_cost_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- CLOUD COST VS CPU USAGE ---")

plt.figure(figsize=(8, 5))

plt.scatter(df["cpu_usage"], df["cost"], alpha=0.6)

plt.title("Cloud Cost vs CPU Usage")
plt.xlabel("CPU Usage (%)")
plt.ylabel("Cloud Cost")

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data" / "cloud_cost_vs_cpu.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- EXPORTING PROVIDER ANALYSIS ---")

provider_summary = df.groupby("cloud_provider").agg(
    Total_Cost=("cost", "sum"),
    Average_Cost=("cost", "mean"),
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(4)

output_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_provider_eda_summary.csv"
)

provider_summary.to_csv(output_path)

print("Provider analysis exported successfully!")
print(provider_summary)