import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# LOAD DATASET

project_folder = Path(__file__).resolve().parent.parent

data_path = project_folder / "Dataset" / "Processed Data" / "cloud_dataset_validated.csv"

output_folder = project_folder / "Dataset" / "Processed Data"

df = pd.read_csv(data_path)

print("\n--- CLOUD PROVIDER & REGION ANALYSIS ---")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nCloud Providers:")
print(df["cloud_provider"].unique())

print("\nCloud Regions:")
print(df["region"].unique())

print("\nProvider and Region Distribution:")
print(df.groupby(["cloud_provider", "region"]).size())

# PROVIDER AND REGION COST ANALYSIS

provider_region_cost = df.groupby(
    ["cloud_provider", "region"]
).agg(
    Total_Records=("cost", "count"),
    Total_Cost=("cost", "sum"),
    Average_Cost=("cost", "mean"),
    Minimum_Cost=("cost", "min"),
    Maximum_Cost=("cost", "max")
).round(4)

print("\n--- PROVIDER-WISE REGION COST ANALYSIS ---")
print(provider_region_cost)

# PROVIDER AND REGION RESOURCE UTILIZATION

provider_region_utilization = df.groupby(
    ["cloud_provider", "region"]
).agg(
    Average_CPU_Usage=("cpu_usage", "mean"),
    Average_Memory_Usage=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(2)

print("\n--- PROVIDER AND REGION RESOURCE UTILIZATION ---")
print(provider_region_utilization)

# PROVIDER AND REGION PERFORMANCE ANALYSIS

provider_region_performance = df.groupby(
    ["cloud_provider", "region"]
).agg(
    Average_Latency=("latency_ms", "mean"),
    Average_Throughput=("throughput", "mean")
).round(2)

print("\n--- PROVIDER AND REGION PERFORMANCE ---")
print(provider_region_performance)

# PROVIDER AND REGION COST RANKING

provider_region_ranking = provider_region_cost[
    ["Total_Cost", "Average_Cost"]
].copy()

provider_region_ranking["Cost_Rank"] = (
    provider_region_ranking["Total_Cost"]
    .rank(ascending=False, method="min")
)

provider_region_ranking = provider_region_ranking.sort_values(
    by="Cost_Rank"
)

print("\n--- PROVIDER AND REGION COST RANKING ---")
print(provider_region_ranking)

# PROVIDER-REGION TOTAL COST CHART

provider_region_cost_chart = provider_region_cost.reset_index()

provider_region_cost_chart["Provider_Region"] = (
    provider_region_cost_chart["cloud_provider"]
    + " - "
    + provider_region_cost_chart["region"]
)

plt.figure(figsize=(12, 6))

plt.bar(
    provider_region_cost_chart["Provider_Region"],
    provider_region_cost_chart["Total_Cost"]
)

plt.title("Total Cloud Cost by Provider and Region")
plt.xlabel("Cloud Provider and Region")
plt.ylabel("Total Cost")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(output_folder / "provider_region_total_cost.png")

plt.show()

print("\nProvider-region total cost chart saved successfully.")

# PROVIDER-REGION AVERAGE COST CHART

plt.figure(figsize=(12, 6))

plt.bar(
    provider_region_cost_chart["Provider_Region"],
    provider_region_cost_chart["Average_Cost"]
)

plt.title("Average Cloud Cost by Provider and Region")
plt.xlabel("Cloud Provider and Region")
plt.ylabel("Average Cost")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(output_folder / "provider_region_average_cost.png")

plt.show()

print("\nProvider-region average cost chart saved successfully.")

# PROVIDER-REGION CPU USAGE CHART

provider_region_utilization_chart = provider_region_utilization.reset_index()

provider_region_utilization_chart["Provider_Region"] = (
    provider_region_utilization_chart["cloud_provider"]
    + " - "
    + provider_region_utilization_chart["region"]
)

plt.figure(figsize=(12, 6))

plt.bar(
    provider_region_utilization_chart["Provider_Region"],
    provider_region_utilization_chart["Average_CPU_Usage"]
)

plt.title("Average CPU Usage by Provider and Region")
plt.xlabel("Cloud Provider and Region")
plt.ylabel("Average CPU Usage (%)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(output_folder / "provider_region_cpu_usage.png")

plt.show()

print("\nProvider-region CPU usage chart saved successfully.")

# PROVIDER-REGION MEMORY USAGE CHART

plt.figure(figsize=(12, 6))

plt.bar(
    provider_region_utilization_chart["Provider_Region"],
    provider_region_utilization_chart["Average_Memory_Usage"]
)

plt.title("Average Memory Usage by Provider and Region")
plt.xlabel("Cloud Provider and Region")
plt.ylabel("Average Memory Usage (%)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(output_folder / "provider_region_memory_usage.png")

plt.show()

print("\nProvider-region memory usage chart saved successfully.")

# PROVIDER-REGION LATENCY CHART

provider_region_performance_chart = provider_region_performance.reset_index()

provider_region_performance_chart["Provider_Region"] = (
    provider_region_performance_chart["cloud_provider"]
    + " - "
    + provider_region_performance_chart["region"]
)

plt.figure(figsize=(12, 6))

plt.bar(
    provider_region_performance_chart["Provider_Region"],
    provider_region_performance_chart["Average_Latency"]
)

plt.title("Average Latency by Provider and Region")
plt.xlabel("Cloud Provider and Region")
plt.ylabel("Average Latency (ms)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(output_folder / "provider_region_latency.png")

plt.show()

print("\nProvider-region latency chart saved successfully.")

# PROVIDER-REGION THROUGHPUT CHART

plt.figure(figsize=(12, 6))

plt.bar(
    provider_region_performance_chart["Provider_Region"],
    provider_region_performance_chart["Average_Throughput"]
)

plt.title("Average Throughput by Provider and Region")
plt.xlabel("Cloud Provider and Region")
plt.ylabel("Average Throughput")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(output_folder / "provider_region_throughput.png")

plt.show()

print("\nProvider-region throughput chart saved successfully.")

# EXPORT COMBINED PROVIDER-REGION ANALYSIS

provider_region_final_analysis = (
    provider_region_cost
    .join(provider_region_utilization)
    .join(provider_region_performance)
    .join(provider_region_ranking[["Cost_Rank"]])
)

provider_region_final_analysis.to_csv(
    output_folder / "provider_region_analysis_summary.csv"
)

print("\n--- FINAL PROVIDER-REGION ANALYSIS ---")
print(provider_region_final_analysis)

print("\nProvider-region analysis summary exported successfully!")

# TOP 5 MOST EXPENSIVE PROVIDER-REGION COMBINATIONS

top_expensive_combinations = provider_region_cost.sort_values(
    by="Total_Cost",
    ascending=False
).head(5)

print("\n--- TOP 5 MOST EXPENSIVE COMBINATIONS ---")
print(top_expensive_combinations)

top_expensive_combinations.to_csv(
    output_folder / "top_5_expensive_provider_regions.csv"
)

print("\nTop 5 expensive combinations exported successfully!")

# PROVIDER-REGION PERFORMANCE RANKING

provider_region_performance_ranking = provider_region_performance.copy()

provider_region_performance_ranking["Latency_Rank"] = (
    provider_region_performance_ranking["Average_Latency"]
    .rank(ascending=True, method="min")
)

provider_region_performance_ranking["Throughput_Rank"] = (
    provider_region_performance_ranking["Average_Throughput"]
    .rank(ascending=False, method="min")
)

provider_region_performance_ranking = (
    provider_region_performance_ranking.sort_values(
        by="Latency_Rank"
    )
)

print("\n--- PROVIDER-REGION PERFORMANCE RANKING ---")
print(provider_region_performance_ranking)

provider_region_performance_ranking.to_csv(
    output_folder / "provider_region_performance_ranking.csv"
)

print("\nProvider-region performance ranking exported successfully!")

# PROVIDER-REGION ANALYSIS REPORT

report_path = output_folder / "provider_region_analysis_report.txt"

with open(report_path, "w") as report:

    report.write("FINOPSFLOW - PROVIDER REGION ANALYSIS REPORT\n")
    report.write("=" * 55 + "\n\n")

    report.write(f"Total Records Analysed: {len(df)}\n")
    report.write(
        f"Cloud Providers: {df['cloud_provider'].nunique()}\n"
    )
    report.write(
        f"Cloud Regions: {df['region'].nunique()}\n\n"
    )

    report.write("PROVIDER-REGION COST ANALYSIS\n")
    report.write("-" * 45 + "\n")
    report.write(provider_region_cost.to_string())
    report.write("\n\n")

    report.write("RESOURCE UTILIZATION ANALYSIS\n")
    report.write("-" * 45 + "\n")
    report.write(provider_region_utilization.to_string())
    report.write("\n\n")

    report.write("PERFORMANCE ANALYSIS\n")
    report.write("-" * 45 + "\n")
    report.write(provider_region_performance.to_string())
    report.write("\n\n")

    report.write("COST RANKING\n")
    report.write("-" * 45 + "\n")
    report.write(provider_region_ranking.to_string())
    report.write("\n\n")

    report.write("PERFORMANCE RANKING\n")
    report.write("-" * 45 + "\n")
    report.write(provider_region_performance_ranking.to_string())
    report.write("\n\n")

    report.write("TOP 5 EXPENSIVE COMBINATIONS\n")
    report.write("-" * 45 + "\n")
    report.write(top_expensive_combinations.to_string())

print("\nProvider-region analysis report generated successfully!")