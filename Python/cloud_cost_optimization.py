import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# Load validated dataset
project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_dataset_validated.csv"
)

df = pd.read_csv(file_path)

print("\n--- CLOUD COST OPTIMIZATION ANALYSIS ---")
print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# Identify underutilized cloud resources

underutilized = df[
    (df["cpu_usage"] < 30) &
    (df["memory_usage"] < 30)
]

print("\n--- UNDERUTILIZED RESOURCES ---")
print("Total Underutilized Resources:", len(underutilized))

print("\nUnderutilized Resource Details:")
print(
    underutilized[
        ["cloud_provider", "region", "vm_type",
         "cpu_usage", "memory_usage", "cost"]
    ].head(10)
)

# Calculate potential cost savings

total_cloud_cost = df["cost"].sum()

underutilized_cost = underutilized["cost"].sum()

potential_savings_percentage = (
    (underutilized_cost / total_cloud_cost) * 100
    if total_cloud_cost > 0 else 0
)

print("\n--- POTENTIAL COST SAVINGS ---")
print("Total Cloud Cost:", round(total_cloud_cost, 4))
print("Underutilized Resource Cost:", round(underutilized_cost, 4))
print("Potential Savings Percentage:",
      round(potential_savings_percentage, 2), "%")

# Compare optimization opportunities by cloud provider

optimization_comparison = df.groupby("cloud_provider").agg(
    Total_Records=("cost", "count"),
    Total_Cost=("cost", "sum")
)

underutilized_by_provider = (
    underutilized.groupby("cloud_provider")
    .agg(
        Underutilized_Count=("cost", "count"),
        Underutilized_Cost=("cost", "sum")
    )
)

optimization_comparison = optimization_comparison.join(
    underutilized_by_provider
).fillna(0)

optimization_comparison["Underutilized_Cost_Percentage"] = (
    optimization_comparison["Underutilized_Cost"] /
    optimization_comparison["Total_Cost"] * 100
).round(2)

print("\n--- OPTIMIZATION COMPARISON BY PROVIDER ---")
print(optimization_comparison.round(4))

# Identify expensive and underutilized resources

cost_threshold = df["cost"].quantile(0.75)

expensive_underutilized = df[
    (df["cpu_usage"] < 30) &
    (df["memory_usage"] < 30) &
    (df["cost"] >= cost_threshold)
]

print("\n--- EXPENSIVE UNDERUTILIZED RESOURCES ---")
print("Cost Threshold:", round(cost_threshold, 4))

print(
    "Total Expensive Underutilized Resources:",
    len(expensive_underutilized)
)

print("\nResource Details:")
print(
    expensive_underutilized[
        ["cloud_provider", "region", "vm_type",
         "cpu_usage", "memory_usage", "cost"]
    ]
)

# Visualize underutilized cost by cloud provider

ax = optimization_comparison[
    "Underutilized_Cost"
].plot(
    kind="bar",
    figsize=(9, 5)
)

ax.set_title("Underutilized Resource Cost by Cloud Provider")
ax.set_xlabel("Cloud Provider")
ax.set_ylabel("Underutilized Cost")
ax.set_xticklabels(["AWS", "Azure", "GCP"], rotation=0)

plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "underutilized_cost_by_provider.png"
)

plt.savefig(chart_path)
plt.show()

print("\nUnderutilized cost chart saved successfully!")

# Visualize underutilized resource count by provider

ax = optimization_comparison[
    "Underutilized_Count"
].plot(
    kind="bar",
    figsize=(9, 5)
)

ax.set_title("Underutilized Resource Count by Cloud Provider")
ax.set_xlabel("Cloud Provider")
ax.set_ylabel("Number of Underutilized Resources")
ax.set_xticklabels(["AWS", "Azure", "GCP"], rotation=0)

plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "underutilized_resource_count.png"
)

plt.savefig(chart_path)
plt.show()

print("\nUnderutilized resource count chart saved successfully!")

# Export cloud optimization analysis

output_folder = (
    project_folder / "Dataset" / "Processed Data"
)

# Export provider comparison
optimization_comparison.to_csv(
    output_folder / "cloud_optimization_summary.csv"
)

# Export underutilized resources
underutilized.to_csv(
    output_folder / "underutilized_cloud_resources.csv",
    index=False
)

# Export expensive underutilized resources
expensive_underutilized.to_csv(
    output_folder / "expensive_underutilized_resources.csv",
    index=False
)

print("\n--- CSV EXPORT ---")
print("Cloud optimization summary exported!")
print("Underutilized resources exported!")
print("Expensive underutilized resources exported!")

# Generate cloud cost optimization report

report_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_cost_optimization_report.txt"
)

with open(report_path, "w") as report:

    report.write("CLOUD COST OPTIMIZATION REPORT\n")
    report.write("=" * 45 + "\n\n")

    report.write(f"Total Records Analysed: {len(df)}\n")
    report.write(f"Total Cloud Cost: {total_cloud_cost:.4f}\n\n")

    report.write("UNDERUTILIZED RESOURCE ANALYSIS\n")
    report.write("-" * 35 + "\n")
    report.write(f"Underutilized Resources: {len(underutilized)}\n")
    report.write(f"Underutilized Cost: {underutilized_cost:.4f}\n")
    report.write(
        f"Potential Optimization Percentage: "
        f"{potential_savings_percentage:.2f}%\n\n"
    )

    report.write("EXPENSIVE UNDERUTILIZED RESOURCES\n")
    report.write("-" * 35 + "\n")
    report.write(
        f"Count: {len(expensive_underutilized)}\n\n"
    )

    report.write("PROVIDER-WISE OPTIMIZATION ANALYSIS\n")
    report.write("-" * 35 + "\n")
    report.write(optimization_comparison.to_string())

print("\nOptimization report generated successfully!")
print("Report Location:", report_path)