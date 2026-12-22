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

print("\n--- CLOUD PERFORMANCE ANALYSIS ---")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# Average performance by cloud provider

performance_comparison = df.groupby("cloud_provider").agg(
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean"),
    Average_Latency=("latency_ms", "mean"),
    Average_Throughput=("throughput", "mean")
).round(2)

print("\n--- PERFORMANCE COMPARISON BY CLOUD PROVIDER ---")
print(performance_comparison)

# Cost and performance correlation

print("\n--- COST VS PERFORMANCE CORRELATION ---")

correlation = df[
    ["cost", "cpu_usage", "memory_usage",
     "latency_ms", "throughput"]
].corr()

print(correlation.round(3))

# Rank cloud providers by latency and throughput

provider_ranking = performance_comparison[
    ["Average_Latency", "Average_Throughput"]
].copy()

provider_ranking["Latency_Rank"] = (
    provider_ranking["Average_Latency"]
    .rank(ascending=True, method="min")
)

provider_ranking["Throughput_Rank"] = (
    provider_ranking["Average_Throughput"]
    .rank(ascending=False, method="min")
)

print("\n--- CLOUD PROVIDER PERFORMANCE RANKING ---")
print(provider_ranking.sort_values("Latency_Rank"))

# Average latency comparison chart

plt.figure(figsize=(8, 5))

plt.bar(
    performance_comparison.index,
    performance_comparison["Average_Latency"]
)

plt.title("Average Latency by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Latency (ms)")

plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "average_latency_by_provider.png"
)

plt.savefig(chart_path)

plt.show()

print("\nAverage latency chart saved successfully!")

# Average throughput comparison chart

plt.figure(figsize=(8, 5))

plt.bar(
    performance_comparison.index,
    performance_comparison["Average_Throughput"]
)

plt.title("Average Throughput by Cloud Provider")
plt.xlabel("Cloud Provider")
plt.ylabel("Average Throughput")

plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "average_throughput_by_provider.png"
)

plt.savefig(chart_path)

plt.show()

print("\nAverage throughput chart saved successfully!")

# Cost vs Latency scatter plot

plt.figure(figsize=(8, 5))

for provider in df["cloud_provider"].unique():
    provider_data = df[df["cloud_provider"] == provider]

    plt.scatter(
        provider_data["cost"],
        provider_data["latency_ms"],
        label=provider,
        alpha=0.6
    )

plt.title("Cloud Cost vs Latency")
plt.xlabel("Cloud Cost")
plt.ylabel("Latency (ms)")
plt.legend()
plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_cost_vs_latency.png"
)

plt.savefig(chart_path)
plt.show()

print("\nCost vs Latency chart saved successfully!")

# Cost vs Throughput scatter plot

plt.figure(figsize=(8, 5))

for provider in df["cloud_provider"].unique():
    provider_data = df[df["cloud_provider"] == provider]

    plt.scatter(
        provider_data["cost"],
        provider_data["throughput"],
        label=provider,
        alpha=0.6
    )

plt.title("Cloud Cost vs Throughput")
plt.xlabel("Cloud Cost")
plt.ylabel("Throughput")
plt.legend()
plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_cost_vs_throughput.png"
)

plt.savefig(chart_path)
plt.show()

print("\nCost vs Throughput chart saved successfully!")

# Export performance comparison

output_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_performance_summary.csv"
)

performance_comparison.to_csv(output_path)

print("\n--- PERFORMANCE SUMMARY EXPORT ---")
print("Performance summary exported successfully!")
print("Saved at:", output_path)

# Export cloud provider performance ranking

ranking_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_provider_performance_ranking.csv"
)

provider_ranking.to_csv(ranking_path)

print("\n--- PROVIDER RANKING EXPORT ---")
print("Provider ranking exported successfully!")
print("Saved at:", ranking_path)

# Generate performance analysis report

report_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_performance_report.txt"
)

with open(report_path, "w") as file:
    file.write("CLOUD PERFORMANCE ANALYSIS REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write("PERFORMANCE COMPARISON BY PROVIDER\n")
    file.write(performance_comparison.to_string())
    file.write("\n\n")

    file.write("CLOUD PROVIDER PERFORMANCE RANKING\n")
    file.write(provider_ranking.to_string())
    file.write("\n\n")

    file.write("COST VS PERFORMANCE CORRELATION\n")
    file.write(correlation.round(3).to_string())
    file.write("\n")

print("\nPerformance report generated successfully!")
print("Report Location:", report_path)