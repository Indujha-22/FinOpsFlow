import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load validated dataset
file_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_dataset_validated.csv"
)

df = pd.read_csv(file_path)

print("\n--- CLOUD REGION ANALYSIS ---")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nAvailable Cloud Regions:")
print(df["region"].unique())

print("\nRecords by Region:")
print(df["region"].value_counts())

# Region-wise cost analysis

region_cost_analysis = df.groupby("region").agg(
    Total_Records=("cost", "count"),
    Total_Cost=("cost", "sum"),
    Average_Cost=("cost", "mean"),
    Minimum_Cost=("cost", "min"),
    Maximum_Cost=("cost", "max")
).round(4)

print("\n--- REGION-WISE COST ANALYSIS ---")
print(region_cost_analysis)

# Region-wise resource utilization

region_utilization = df.groupby("region").agg(
    Average_CPU_Usage=("cpu_usage", "mean"),
    Average_Memory_Usage=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(2)

print("\n--- REGION-WISE RESOURCE UTILIZATION ---")
print(region_utilization)

# Region-wise performance analysis

region_performance = df.groupby("region").agg(
    Average_Latency=("latency_ms", "mean"),
    Average_Throughput=("throughput", "mean")
).round(2)

print("\n--- REGION-WISE PERFORMANCE ANALYSIS ---")
print(region_performance)

# Rank regions by total cloud cost

region_cost_ranking = region_cost_analysis[
    ["Total_Cost", "Average_Cost"]
].copy()

region_cost_ranking["Cost_Rank"] = (
    region_cost_ranking["Total_Cost"]
    .rank(ascending=False, method="min")
)

region_cost_ranking = region_cost_ranking.sort_values(
    "Cost_Rank"
)

print("\n--- REGION COST RANKING ---")
print(region_cost_ranking)

# REGION-WISE TOTAL COST CHART

import matplotlib.pyplot as plt
from pathlib import Path

output_folder = Path(__file__).resolve().parent.parent / "Dataset" / "Processed Data"

plt.figure(figsize=(10, 6))

plt.bar(
    region_cost_analysis.index,
    region_cost_analysis["Total_Cost"]
)

plt.title("Total Cloud Cost by Region")
plt.xlabel("Cloud Region")
plt.ylabel("Total Cost")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(output_folder / "region_wise_total_cost.png")

plt.show()

print("\nRegion-wise total cost chart saved successfully.")

# REGION-WISE AVERAGE COST CHART

plt.figure(figsize=(10, 6))

plt.bar(
    region_cost_analysis.index,
    region_cost_analysis["Average_Cost"]
)

plt.title("Average Cloud Cost by Region")
plt.xlabel("Cloud Region")
plt.ylabel("Average Cost")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(output_folder / "region_wise_average_cost.png")

plt.show()

print("\nRegion-wise average cost chart saved successfully.")

# REGION-WISE CPU USAGE CHART

plt.figure(figsize=(10, 6))

plt.bar(
    region_utilization.index,
    region_utilization["Average_CPU_Usage"]
)

plt.title("Average CPU Usage by Region")
plt.xlabel("Cloud Region")
plt.ylabel("Average CPU Usage (%)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(output_folder / "region_wise_cpu_usage.png")

plt.show()

print("\nRegion-wise CPU usage chart saved successfully.")

# REGION-WISE MEMORY USAGE CHART

plt.figure(figsize=(10, 6))

plt.bar(
    region_utilization.index,
    region_utilization["Average_Memory_Usage"]
)

plt.title("Average Memory Usage by Region")
plt.xlabel("Cloud Region")
plt.ylabel("Average Memory Usage (%)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(output_folder / "region_wise_memory_usage.png")

plt.show()

print("\nRegion-wise memory usage chart saved successfully.")

# REGION-WISE LATENCY CHART

plt.figure(figsize=(10, 6))

plt.bar(
    region_performance.index,
    region_performance["Average_Latency"]
)

plt.title("Average Latency by Region")
plt.xlabel("Cloud Region")
plt.ylabel("Average Latency (ms)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(output_folder / "region_wise_latency.png")

plt.show()

print("\nRegion-wise latency chart saved successfully.")

# REGION-WISE THROUGHPUT CHART

plt.figure(figsize=(10, 6))

plt.bar(
    region_performance.index,
    region_performance["Average_Throughput"]
)

plt.title("Average Throughput by Region")
plt.xlabel("Cloud Region")
plt.ylabel("Average Throughput")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(output_folder / "region_wise_throughput.png")

plt.show()

print("\nRegion-wise throughput chart saved successfully.")

# EXPORT REGION ANALYSIS TO CSV

region_final_analysis = (
    region_cost_analysis
    .join(region_utilization)
    .join(region_performance)
    .join(region_cost_ranking[["Cost_Rank"]])
)

region_final_analysis.to_csv(
    output_folder / "cloud_region_analysis_summary.csv"
)

print("\nRegion analysis summary exported successfully!")
print(region_final_analysis)

# TOP 3 MOST EXPENSIVE REGIONS

top_expensive_regions = region_cost_analysis.sort_values(
    by="Total_Cost",
    ascending=False
).head(3)

print("\n--- TOP 3 MOST EXPENSIVE REGIONS ---")
print(top_expensive_regions)

top_expensive_regions.to_csv(
    output_folder / "top_expensive_cloud_regions.csv"
)

print("\nTop expensive regions exported successfully!")

# REGION PERFORMANCE RANKING

region_performance_ranking = region_performance.copy()

region_performance_ranking["Latency_Rank"] = (
    region_performance_ranking["Average_Latency"]
    .rank(ascending=True, method="min")
)

region_performance_ranking["Throughput_Rank"] = (
    region_performance_ranking["Average_Throughput"]
    .rank(ascending=False, method="min")
)

region_performance_ranking = region_performance_ranking.sort_values(
    by="Latency_Rank"
)

print("\n--- REGION PERFORMANCE RANKING ---")
print(region_performance_ranking)

region_performance_ranking.to_csv(
    output_folder / "region_performance_ranking.csv"
)

print("\nRegion performance ranking exported successfully!")

# REGION ANALYSIS REPORT

report_path = output_folder / "cloud_region_analysis_report.txt"

with open(report_path, "w") as report:

    report.write("FINOPSFLOW - CLOUD REGION ANALYSIS REPORT\n")
    report.write("=" * 50 + "\n\n")

    report.write(f"Total Records Analysed: {len(df)}\n")
    report.write(f"Total Regions Analysed: {df['region'].nunique()}\n\n")

    report.write("REGION-WISE COST ANALYSIS\n")
    report.write("-" * 40 + "\n")
    report.write(region_cost_analysis.to_string())
    report.write("\n\n")

    report.write("REGION-WISE RESOURCE UTILIZATION\n")
    report.write("-" * 40 + "\n")
    report.write(region_utilization.to_string())
    report.write("\n\n")

    report.write("REGION-WISE PERFORMANCE\n")
    report.write("-" * 40 + "\n")
    report.write(region_performance.to_string())
    report.write("\n\n")

    report.write("REGION PERFORMANCE RANKING\n")
    report.write("-" * 40 + "\n")
    report.write(region_performance_ranking.to_string())
    report.write("\n\n")

    report.write("TOP 3 MOST EXPENSIVE REGIONS\n")
    report.write("-" * 40 + "\n")
    report.write(top_expensive_regions.to_string())

print("\nRegion analysis report generated successfully!")