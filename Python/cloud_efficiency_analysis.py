import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load validated dataset
file_path = (
    project_folder
    / "Dataset"
    / "Processed Data"
    / "cloud_dataset_validated.csv"
)

df = pd.read_csv(file_path)

# Display dataset information
print("\n--- CLOUD RESOURCE EFFICIENCY ANALYSIS ---")

print("\nDataset Shape:", df.shape)

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\n--- COST PER vCPU ANALYSIS ---")

df["cost_per_vCPU"] = df["cost"] / df["vCPU"]

print(df[[
    "cloud_provider",
    "vm_type",
    "vCPU",
    "cost",
    "cost_per_vCPU"
]].head(10))

print("\nAverage Cost per vCPU by Provider:")

vcpu_analysis = df.groupby("cloud_provider")["cost_per_vCPU"].mean()

print(vcpu_analysis.round(4))

print("\n--- COST PER GB OF RAM ANALYSIS ---")

df["cost_per_GB_RAM"] = df["cost"] / df["RAM_GB"]

print(df[[
    "cloud_provider",
    "vm_type",
    "RAM_GB",
    "cost",
    "cost_per_GB_RAM"
]].head(10))

print("\nAverage Cost per GB of RAM by Provider:")

ram_analysis = df.groupby("cloud_provider")["cost_per_GB_RAM"].mean()

print(ram_analysis.round(4))

print("\n--- CLOUD RESOURCE EFFICIENCY COMPARISON ---")

efficiency_analysis = df.groupby("cloud_provider").agg(
    Average_Cost=("cost", "mean"),
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean"),
    Average_vCPU=("vCPU", "mean"),
    Average_RAM=("RAM_GB", "mean"),
    Cost_per_vCPU=("cost_per_vCPU", "mean"),
    Cost_per_GB_RAM=("cost_per_GB_RAM", "mean")
).round(4)

print(efficiency_analysis)

print("\n--- UNDERUTILIZED RESOURCE ANALYSIS ---")

underutilized_resources = df[
    (df["cpu_usage"] < 30) &
    (df["memory_usage"] < 30)
]

print("Total Underutilized Records:", len(underutilized_resources))

print("\nUnderutilized Resources by Provider:")

print(
    underutilized_resources["cloud_provider"].value_counts()
)

print("\nUnderutilized Resource Details:")

print(
    underutilized_resources[
        ["cloud_provider", "region", "vm_type",
         "cpu_usage", "memory_usage", "cost"]
    ].head(10)
)

print("\n--- UNDERUTILIZED RESOURCE COST ANALYSIS ---")

underutilized_cost = underutilized_resources["cost"].sum()

print(
    "Total Cost of Underutilized Records:",
    round(underutilized_cost, 4)
)

print(
    "Number of Underutilized Records:",
    len(underutilized_resources)
)

if df["cost"].sum() > 0:
    cost_percentage = (
        underutilized_cost / df["cost"].sum()
    ) * 100

    print(
        "Percentage of Total Cost:",
        round(cost_percentage, 2),
        "%"
    )
    
    print("\n--- HIGH-COST LOW-UTILIZATION RESOURCES ---")

cost_threshold = df["cost"].quantile(0.75)

high_cost_low_usage = df[
    (df["cost"] >= cost_threshold) &
    (df["cpu_usage"] < 30) &
    (df["memory_usage"] < 30)
]

print("Cost Threshold:", round(cost_threshold, 4))

print("Matching Records:", len(high_cost_low_usage))

print("\nIdentified Resources:")

print(
    high_cost_low_usage[
        ["cloud_provider", "region", "vm_type",
         "cpu_usage", "memory_usage", "cost"]
    ]
)

print("\n--- CLOUD PROVIDER EFFICIENCY RANKING ---")

efficiency_ranking = (
    df.groupby("cloud_provider")["cost_per_vCPU"]
    .mean()
    .sort_values(ascending=True)
)

print("\nRanking (Lowest Cost per vCPU First):")
print(efficiency_ranking.round(4))

print(
    "\nLowest Average Cost per vCPU:",
    efficiency_ranking.index[0]
)

print(
    "Highest Average Cost per vCPU:",
    efficiency_ranking.index[-1]
)

import matplotlib.pyplot as plt

print("\n--- COST PER vCPU CHART ---")

vcpu_cost_chart = df.groupby("cloud_provider")["cost_per_vCPU"].mean()

plt.figure(figsize=(8, 5))

vcpu_cost_chart.plot(kind="bar")

plt.title("Average Cost per vCPU by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Cost per vCPU")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data"
    / "cost_per_vcpu_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- COST PER GB RAM CHART ---")

ram_cost_chart = df.groupby("cloud_provider")["cost_per_GB_RAM"].mean()

plt.figure(figsize=(8, 5))

ram_cost_chart.plot(kind="bar")

plt.title("Average Cost per GB RAM by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Cost per GB RAM")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data"
    / "cost_per_gb_ram_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- UNDERUTILIZED RESOURCES CHART ---")

underutilized_count = (
    underutilized_resources["cloud_provider"].value_counts()
)

plt.figure(figsize=(8, 5))

underutilized_count.plot(kind="bar")

plt.title("Underutilized Resources by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data"
    / "underutilized_resources_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- CLOUD RESOURCE EFFICIENCY CHART ---")

efficiency_chart = df.groupby("cloud_provider").agg(
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean")
)

efficiency_chart.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("CPU and Memory Usage by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Usage (%)")
plt.xticks(rotation=0)
plt.legend(title="Resource")

plt.tight_layout()

plt.savefig(
    project_folder / "Dataset" / "Processed Data"
    / "cloud_resource_efficiency_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n--- EXPORTING CLOUD EFFICIENCY ANALYSIS ---")

efficiency_summary = df.groupby("cloud_provider").agg(
    Average_Cost=("cost", "mean"),
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean"),
    Average_vCPU=("vCPU", "mean"),
    Average_RAM=("RAM_GB", "mean"),
    Cost_per_vCPU=("cost_per_vCPU", "mean"),
    Cost_per_GB_RAM=("cost_per_GB_RAM", "mean")
).round(4)

output_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_efficiency_summary.csv"
)

efficiency_summary.to_csv(output_path)

print("Efficiency summary exported successfully!")
print(efficiency_summary)

print("\n--- EXPORTING UNDERUTILIZED RESOURCES ---")

output_path = (
    project_folder / "Dataset" / "Processed Data"
    / "underutilized_resources.csv"
)

underutilized_resources.to_csv(
    output_path,
    index=False
)

print("Underutilized resource records exported successfully!")
print("Total Records:", len(underutilized_resources))

print("\n--- GENERATING CLOUD EFFICIENCY REPORT ---")

report_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_efficiency_report.txt"
)

with open(report_path, "w") as report:

    report.write("FINOPSFLOW - CLOUD RESOURCE EFFICIENCY REPORT\n")
    report.write("=" * 55 + "\n\n")

    report.write(f"Total Dataset Records: {len(df)}\n\n")

    report.write("CLOUD PROVIDER EFFICIENCY COMPARISON\n")
    report.write("-" * 40 + "\n")
    report.write(efficiency_analysis.to_string())
    report.write("\n\n")

    report.write("UNDERUTILIZED RESOURCE ANALYSIS\n")
    report.write("-" * 40 + "\n")
    report.write(
        f"Total Underutilized Records: {len(underutilized_resources)}\n"
    )
    report.write(
        f"Associated Cost: {underutilized_cost:.4f}\n\n"
    )

    report.write("COST PER vCPU RANKING\n")
    report.write("-" * 40 + "\n")
    report.write(efficiency_ranking.round(4).to_string())

print("Cloud Efficiency Report generated successfully!")