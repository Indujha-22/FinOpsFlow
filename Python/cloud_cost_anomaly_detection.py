import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# Load the validated dataset
project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_dataset_validated.csv"
)

df = pd.read_csv(file_path)

print("\n--- CLOUD COST ANOMALY DETECTION ---")
print("Dataset Shape:", df.shape)
print("\nCost Summary:")
print(df["cost"].describe())

# Calculate average and standard deviation of cost

average_cost = df["cost"].mean()
std_cost = df["cost"].std()

print("\n--- COST STATISTICS ---")
print("Average Cost:", round(average_cost, 4))
print("Standard Deviation:", round(std_cost, 4))

# Detect cost anomalies using Z-score

df["cost_zscore"] = (df["cost"] - average_cost) / std_cost

df["zscore_anomaly"] = df["cost_zscore"].abs() > 3

anomalies = df[df["zscore_anomaly"]]

print("\n--- Z-SCORE ANOMALY DETECTION ---")
print("Total Anomalies Found:", len(anomalies))

print("\nAnomaly Records:")
print(anomalies[["cloud_provider", "cost", "cost_zscore"]])

# Detect cost outliers using IQR

Q1 = df["cost"].quantile(0.25)
Q3 = df["cost"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - (1.5 * IQR)
upper_limit = Q3 + (1.5 * IQR)

df["iqr_anomaly"] = (
    (df["cost"] < lower_limit) |
    (df["cost"] > upper_limit)
)

iqr_anomalies = df[df["iqr_anomaly"]]

print("\n--- IQR ANOMALY DETECTION ---")
print("Q1:", round(Q1, 4))
print("Q3:", round(Q3, 4))
print("IQR:", round(IQR, 4))
print("Lower Limit:", round(lower_limit, 4))
print("Upper Limit:", round(upper_limit, 4))
print("Total IQR Anomalies:", len(iqr_anomalies))

print("\nIQR Anomaly Records:")
print(iqr_anomalies[["cloud_provider", "cost"]])

# Compare anomalies across cloud providers

anomaly_comparison = df.groupby("cloud_provider").agg(
    Total_Records=("cost", "count"),
    Z_Score_Anomalies=("zscore_anomaly", "sum"),
    IQR_Anomalies=("iqr_anomaly", "sum")
)

print("\n--- ANOMALY COMPARISON BY CLOUD PROVIDER ---")
print(anomaly_comparison)

# Identify high-cost unusual records

high_cost_anomalies = df[
    (df["iqr_anomaly"] == True) &
    (df["cost"] > Q3)
]

print("\n--- HIGH-COST ANOMALIES ---")
print("Total High-Cost Anomalies:", len(high_cost_anomalies))

print(
    high_cost_anomalies[
        ["cloud_provider", "region", "vm_type", "cost", "cpu_usage", "memory_usage"]
    ]
)

# Visualize anomaly comparison by cloud provider

ax = anomaly_comparison[
    ["Z_Score_Anomalies", "IQR_Anomalies"]
].plot(kind="bar", figsize=(9, 5))

ax.set_title("Cost Anomaly Comparison by Cloud Provider")
ax.set_xlabel("Cloud Provider")
ax.set_ylabel("Number of Anomalies")
ax.set_xticklabels(["AWS", "Azure", "GCP"], rotation=0)
ax.set_ylim(0, 1)

ax.text(
    0.5, 0.5,
    "No anomalies detected",
    transform=ax.transAxes,
    ha="center",
    fontsize=14
)

plt.tight_layout()

chart_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_cost_anomaly_comparison.png"
)

plt.savefig(chart_path)
plt.show()

print("\nAnomaly comparison chart saved successfully!")

# Export anomaly records to CSV

all_anomalies = df[
    (df["zscore_anomaly"] == True) |
    (df["iqr_anomaly"] == True)
]

output_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_cost_anomalies.csv"
)

all_anomalies.to_csv(output_path, index=False)

print("\n--- ANOMALY EXPORT ---")
print("Total Anomaly Records:", len(all_anomalies))
print("File saved successfully:", output_path)

# Generate Cloud Cost Anomaly Detection Report

report_path = (
    project_folder / "Dataset" / "Processed Data"
    / "cloud_cost_anomaly_report.txt"
)

with open(report_path, "w") as report:

    report.write("CLOUD COST ANOMALY DETECTION REPORT\n")
    report.write("=" * 45 + "\n\n")

    report.write(f"Total Records Analysed: {len(df)}\n")
    report.write(f"Average Cost: {average_cost:.4f}\n")
    report.write(f"Standard Deviation: {std_cost:.4f}\n\n")

    report.write("Z-SCORE ANALYSIS\n")
    report.write("-" * 30 + "\n")
    report.write(f"Anomalies Detected: {len(anomalies)}\n\n")

    report.write("IQR ANALYSIS\n")
    report.write("-" * 30 + "\n")
    report.write(f"Q1: {Q1:.4f}\n")
    report.write(f"Q3: {Q3:.4f}\n")
    report.write(f"IQR: {IQR:.4f}\n")
    report.write(f"Upper Limit: {upper_limit:.4f}\n")
    report.write(f"Lower Limit: {lower_limit:.4f}\n")
    report.write(f"IQR Anomalies: {len(iqr_anomalies)}\n\n")

    report.write("HIGH-COST ANOMALIES\n")
    report.write("-" * 30 + "\n")
    report.write(f"High-Cost Records: {len(high_cost_anomalies)}\n\n")

    report.write("ANOMALIES BY CLOUD PROVIDER\n")
    report.write("-" * 30 + "\n")
    report.write(anomaly_comparison.to_string())

print("\nAnomaly detection report saved successfully!")
print("Report Location:", report_path)