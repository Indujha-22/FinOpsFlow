
import pandas as pd
from pathlib import Path

# Locating the dataset path
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "Dataset" / "Raw Data" / "Cloud_Dataset.csv"

# Loading the dataset
df = pd.read_csv(file_path)

# Display the first 5 records
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# Display dataset dimensions
print("\n--- DATASET DIMENSIONS ---")
print("Rows and Columns:", df.shape)

# Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Display dataset information
print("\n--- DATASET INFORMATION ---")
df.info()


# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Count duplicate rows
print("\n--- DUPLICATE RECORDS ---")
print("Duplicate rows:", df.duplicated().sum())

# Check unique cloud providers
print("\n--- CLOUD PROVIDERS ---")
print(df["cloud_provider"].unique())


# Convert timestamp from text to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Verify the conversion
print("\n--- UPDATED DATA TYPES ---")
print(df["timestamp"].dtype)

# Display date range
print("\n--- DATE RANGE ---")
print("Start Date:", df["timestamp"].min())
print("End Date:", df["timestamp"].max())

# Display updated dataset information
print("\n--- UPDATED DATASET ---")
df.info()


# Save the cleaned dataset

output_folder = project_folder / "Dataset" / "Processed Data"

# Create folder if it does not exist
output_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned data
output_file = output_folder / "cloud_dataset_cleaned.csv"

df.to_csv(output_file, index=False)

print("\n--- EXPORT COMPLETED ---")
print("Cleaned dataset saved at:", output_file)


# Cloud Provider Cost Analysis

provider_analysis = df.groupby("cloud_provider").agg(
    Total_Cost=("cost", "sum"),
    Average_Cost=("cost", "mean"),
    Average_CPU_Usage=("cpu_usage", "mean"),
    Average_Memory_Usage=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(4)

print("\n--- CLOUD PROVIDER ANALYSIS ---")
print(provider_analysis)

# Save provider analysis
summary_file = output_folder / "cloud_provider_analysis.csv"

provider_analysis.to_csv(summary_file)

print("\nProvider analysis saved at:", summary_file)


# Resource Utilization Analysis

resource_analysis = df.groupby("cloud_provider").agg(
    Average_CPU=("cpu_usage", "mean"),
    Average_Memory=("memory_usage", "mean"),
    Average_Utilization=("utilization", "mean")
).round(2)

print("\n--- RESOURCE UTILIZATION ANALYSIS ---")
print(resource_analysis)

# Save resource analysis
resource_file = output_folder / "resource_utilization_analysis.csv"

resource_analysis.to_csv(resource_file)

print("\nResource analysis saved at:", resource_file)
