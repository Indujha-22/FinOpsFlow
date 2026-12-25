import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# LOAD DATASET

project_folder = Path(__file__).resolve().parent.parent

data_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_dataset_validated.csv"
)

output_folder = project_folder / "Dataset" / "Processed Data"

df = pd.read_csv(data_path)

print("\n--- CLOUD RESOURCE ALLOCATION ANALYSIS ---")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nAvailable Cloud Providers:")
print(df["cloud_provider"].unique())

print("\nResource Allocation Columns:")
print(df[["vCPU", "RAM_GB", "cpu_usage", "memory_usage"]].head())


# RESOURCE ALLOCATION BY CLOUD PROVIDER

provider_resource_allocation = df.groupby("cloud_provider").agg(
    Total_Records=("vCPU", "count"),
    Total_vCPU_Allocated=("vCPU", "sum"),
    Average_vCPU=("vCPU", "mean"),
    Total_RAM_Allocated=("RAM_GB", "sum"),
    Average_RAM=("RAM_GB", "mean")
).round(2)

print("\n--- PROVIDER RESOURCE ALLOCATION ---")
print(provider_resource_allocation)


# ACTUAL CPU AND MEMORY USAGE BY PROVIDER

provider_actual_usage = df.groupby("cloud_provider").agg(
    Average_CPU_Usage=("cpu_usage", "mean"),
    Average_Memory_Usage=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(2)

print("\n--- ACTUAL RESOURCE USAGE BY PROVIDER ---")
print(provider_actual_usage)

# CPU ALLOCATION EFFICIENCY

df["CPU_Allocation_Efficiency"] = (
    df["cpu_usage"] / 100
)

provider_cpu_efficiency = df.groupby("cloud_provider").agg(
    Average_CPU_Efficiency=("CPU_Allocation_Efficiency", "mean")
).round(4)

provider_cpu_efficiency["Average_CPU_Efficiency"] *= 100

print("\n--- CPU ALLOCATION EFFICIENCY ---")
print(provider_cpu_efficiency)

# MEMORY ALLOCATION EFFICIENCY

df["Memory_Allocation_Efficiency"] = (
    df["memory_usage"] / 100
)

provider_memory_efficiency = df.groupby("cloud_provider").agg(
    Average_Memory_Efficiency=("Memory_Allocation_Efficiency", "mean")
).round(4)

provider_memory_efficiency["Average_Memory_Efficiency"] *= 100

print("\n--- MEMORY ALLOCATION EFFICIENCY ---")
print(provider_memory_efficiency)

# IDENTIFY UNDERUTILIZED CPU RESOURCES

underutilized_cpu = df[df["cpu_usage"] < 30].copy()

print("\n--- UNDERUTILIZED CPU RESOURCES ---")

print("Total Underutilized CPU Records:", len(underutilized_cpu))

print("\nUnderutilized CPU Records by Provider:")
print(underutilized_cpu["cloud_provider"].value_counts())

print("\nUnderutilized CPU Details:")
print(
    underutilized_cpu[
        ["cloud_provider", "region", "vCPU", "cpu_usage", "cost"]
    ].head(10)
)

# IDENTIFY UNDERUTILIZED MEMORY RESOURCES

underutilized_memory = df[df["memory_usage"] < 30].copy()

print("\n--- UNDERUTILIZED MEMORY RESOURCES ---")

print("Total Underutilized Memory Records:", len(underutilized_memory))

print("\nUnderutilized Memory Records by Provider:")
print(underutilized_memory["cloud_provider"].value_counts())

print("\nUnderutilized Memory Details:")
print(
    underutilized_memory[
        ["cloud_provider", "region", "RAM_GB", "memory_usage", "cost"]
    ].head(10)
)

# IDENTIFY RESOURCES UNDERUTILIZED IN BOTH CPU AND MEMORY

underutilized_resources = df[
    (df["cpu_usage"] < 30) &
    (df["memory_usage"] < 30)
].copy()

print("\n--- RESOURCES UNDERUTILIZED IN BOTH CPU AND MEMORY ---")

print("Total Underutilized Resources:", len(underutilized_resources))

print("\nUnderutilized Resources by Provider:")
print(underutilized_resources["cloud_provider"].value_counts())

print("\nUnderutilized Resource Details:")
print(
    underutilized_resources[
        ["cloud_provider", "region", "vm_type",
         "vCPU", "RAM_GB", "cpu_usage", "memory_usage", "cost"]
    ].head(10)
)

# CALCULATE POTENTIAL OPTIMIZATION COST

total_cloud_cost = df["cost"].sum()

underutilized_cost = underutilized_resources["cost"].sum()

optimization_percentage = (
    underutilized_cost / total_cloud_cost
) * 100

print("\n--- POTENTIAL COST OPTIMIZATION ---")

print("Total Cloud Cost:", round(total_cloud_cost, 4))

print("Underutilized Resource Cost:", round(underutilized_cost, 4))

print(
    "Percentage of Cost Associated with Underutilized Resources:",
    round(optimization_percentage, 2), "%"
)

# CLOUD PROVIDER RESOURCE ALLOCATION COMPARISON

provider_allocation_comparison = df.groupby("cloud_provider").agg(
    Total_Records=("vCPU", "count"),
    Total_vCPU=("vCPU", "sum"),
    Average_vCPU=("vCPU", "mean"),
    Total_RAM_GB=("RAM_GB", "sum"),
    Average_RAM_GB=("RAM_GB", "mean"),
    Average_CPU_Usage=("cpu_usage", "mean"),
    Average_Memory_Usage=("memory_usage", "mean"),
    Total_Cost=("cost", "sum")
).round(2)

print("\n--- CLOUD PROVIDER RESOURCE ALLOCATION COMPARISON ---")
print(provider_allocation_comparison)

# CPU ALLOCATION COMPARISON CHART

plt.figure(figsize=(9, 5))

provider_allocation_comparison["Total_vCPU"].plot(
    kind="bar",
    title="Total vCPU Allocation by Cloud Provider"
)

plt.xlabel("Cloud Provider")
plt.ylabel("Total Allocated vCPU")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(output_folder / "cpu_allocation_by_provider.png")

plt.show()

plt.close()

# RAM ALLOCATION COMPARISON CHART

plt.figure(figsize=(9, 5))

provider_allocation_comparison["Total_RAM_GB"].plot(
    kind="bar",
    title="Total RAM Allocation by Cloud Provider"
)

plt.xlabel("Cloud Provider")
plt.ylabel("Total Allocated RAM (GB)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(output_folder / "ram_allocation_by_provider.png")

plt.show()

plt.close()

# CPU USAGE COMPARISON CHART

plt.figure(figsize=(9, 5))

provider_allocation_comparison["Average_CPU_Usage"].plot(
    kind="bar",
    title="Average CPU Usage by Cloud Provider"
)

plt.xlabel("Cloud Provider")
plt.ylabel("Average CPU Usage (%)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(output_folder / "average_cpu_usage_allocation.png")

plt.show()

plt.close()

# MEMORY USAGE COMPARISON CHART

plt.figure(figsize=(9, 5))

provider_allocation_comparison["Average_Memory_Usage"].plot(
    kind="bar",
    title="Average Memory Usage by Cloud Provider"
)

plt.xlabel("Cloud Provider")
plt.ylabel("Average Memory Usage (%)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(output_folder / "average_memory_usage_allocation.png")

plt.show()

plt.close()

# UNDERUTILIZED RESOURCE COUNT BY PROVIDER

underutilized_provider_count = (
    underutilized_resources["cloud_provider"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(9, 5))

underutilized_provider_count.plot(
    kind="bar",
    title="Underutilized Resources by Cloud Provider"
)

plt.xlabel("Cloud Provider")
plt.ylabel("Number of Underutilized Resources")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(output_folder / "underutilized_resources_by_provider.png")

plt.show()

plt.close()

# EXPORT RESOURCE ALLOCATION SUMMARY

provider_allocation_comparison.to_csv(
    output_folder / "cloud_resource_allocation_summary.csv"
)

print("\nResource Allocation Summary exported successfully!")

# EXPORT UNDERUTILIZED RESOURCES

underutilized_resources.to_csv(
    output_folder / "underutilized_resource_allocation.csv",
    index=False
)

print("\nUnderutilized Resources exported successfully!")

# RESOURCE ALLOCATION ANALYSIS REPORT

report_path = output_folder / "cloud_resource_allocation_report.txt"

with open(report_path, "w", encoding="utf-8") as report:

    report.write("CLOUD RESOURCE ALLOCATION ANALYSIS\n")
    report.write("=" * 45 + "\n\n")

    report.write(f"Total Records: {len(df)}\n")
    report.write(f"Total Cloud Cost: {total_cloud_cost:.4f}\n\n")

    report.write("PROVIDER RESOURCE ALLOCATION\n")
    report.write("-" * 35 + "\n")
    report.write(provider_allocation_comparison.to_string())
    report.write("\n\n")

    report.write("UNDERUTILIZED RESOURCE ANALYSIS\n")
    report.write("-" * 35 + "\n")
    report.write(f"Underutilized Resources: {len(underutilized_resources)}\n")
    report.write(f"Underutilized Resource Cost: {underutilized_cost:.4f}\n")
    report.write(f"Potential Optimization Exposure: {optimization_percentage:.2f}%\n\n")

    report.write("DATASET LIMITATION\n")
    report.write("-" * 35 + "\n")
    report.write(
        "Underutilization is identified using a project-defined threshold "
        "of CPU usage below 30% and memory usage below 30%. "
        "This is a screening indicator, not a confirmed cost saving.\n"
    )

print("\nResource Allocation Report generated successfully!")
print("Report Location:", report_path)

# UNDERUTILIZED RESOURCE COST BY PROVIDER

underutilized_cost_by_provider = (
    underutilized_resources.groupby("cloud_provider")["cost"]
    .sum()
    .round(4)
)

print("\n--- UNDERUTILIZED RESOURCE COST BY PROVIDER ---")
print(underutilized_cost_by_provider)

# CREATE CHART

plt.figure(figsize=(9, 5))

underutilized_cost_by_provider.plot(
    kind="bar",
    title="Underutilized Resource Cost by Cloud Provider"
)

plt.xlabel("Cloud Provider")
plt.ylabel("Underutilized Resource Cost")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(output_folder / "underutilized_resource_cost_by_provider.png")

plt.show()
plt.close()

# EXPORT UNDERUTILIZED COST SUMMARY

underutilized_cost_summary = (
    underutilized_resources.groupby("cloud_provider")
    .agg(
        Underutilized_Resource_Count=("cost", "count"),
        Underutilized_Total_Cost=("cost", "sum"),
        Average_Underutilized_Cost=("cost", "mean")
    )
    .round(4)
)

underutilized_cost_summary.to_csv(
    output_folder / "underutilized_cost_summary_by_provider.csv"
)

print("\n--- UNDERUTILIZED COST SUMMARY ---")
print(underutilized_cost_summary)

print("\nUnderutilized Cost Summary exported successfully!")

# RESOURCE ALLOCATION EFFICIENCY RANKING

allocation_ranking = provider_allocation_comparison[
    ["Average_CPU_Usage", "Average_Memory_Usage"]
].copy()

allocation_ranking["CPU_Usage_Rank"] = (
    allocation_ranking["Average_CPU_Usage"]
    .rank(ascending=False, method="min")
)

allocation_ranking["Memory_Usage_Rank"] = (
    allocation_ranking["Average_Memory_Usage"]
    .rank(ascending=False, method="min")
)

allocation_ranking["Combined_Rank"] = (
    allocation_ranking["CPU_Usage_Rank"] +
    allocation_ranking["Memory_Usage_Rank"]
)

allocation_ranking = allocation_ranking.sort_values("Combined_Rank")

print("\n--- RESOURCE USAGE RANKING ---")
print(allocation_ranking)

# EXPORT RESOURCE USAGE RANKING

allocation_ranking.to_csv(
    output_folder / "cloud_resource_usage_ranking.csv"
)

print("\nResource Usage Ranking exported successfully!")

# EXPORT COMPLETE RESOURCE ALLOCATION ANALYSIS

complete_allocation_analysis = (
    df.groupby(["cloud_provider", "region", "vm_type"])
    .agg(
        Resource_Count=("vCPU", "count"),
        Total_vCPU=("vCPU", "sum"),
        Average_vCPU=("vCPU", "mean"),
        Total_RAM_GB=("RAM_GB", "sum"),
        Average_RAM_GB=("RAM_GB", "mean"),
        Average_CPU_Usage=("cpu_usage", "mean"),
        Average_Memory_Usage=("memory_usage", "mean"),
        Average_Utilization=("utilization", "mean"),
        Total_Cost=("cost", "sum")
    )
    .round(2)
    .reset_index()
)

complete_allocation_analysis.to_csv(
    output_folder / "complete_resource_allocation_analysis.csv",
    index=False
)

print("\nComplete Resource Allocation Analysis exported!")
print(complete_allocation_analysis.head(10))
