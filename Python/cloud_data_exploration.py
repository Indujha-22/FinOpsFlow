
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


# Numerical Data Validation

print("\n--- NUMERICAL COLUMN SUMMARY ---")

print(df.describe())

# Check for negative values
numeric_columns = df.select_dtypes(include="number").columns

print("\n--- NEGATIVE VALUE CHECK ---")

for column in numeric_columns:
    negative_count = (df[column] < 0).sum()
    print(f"{column}: {negative_count} negative values")

    
# Categorical Data Validation

categorical_columns = ["cloud_provider", "region", "vm_type", "target"]

print("\n--- CATEGORICAL DATA VALIDATION ---")

for column in categorical_columns:
    print(f"\nColumn: {column}")
    print("Unique Values:", df[column].nunique())
    print(df[column].value_counts())


# Text Data Cleaning

text_columns = df.select_dtypes(include="str").columns

print("\n--- TEXT FORMATTING CHECK ---")

for column in text_columns:
    leading_spaces = df[column].str.startswith(" ").sum()
    trailing_spaces = df[column].str.endswith(" ").sum()

    print(f"\nColumn: {column}")
    print("Leading Spaces:", leading_spaces)
    print("Trailing Spaces:", trailing_spaces)

# Check empty text values
print("\n--- EMPTY TEXT VALUES ---")

for column in text_columns:
    empty_count = (df[column].str.strip() == "").sum()
    print(f"{column}: {empty_count}")


# Standardize Text Columns

text_columns = df.select_dtypes(include="str").columns

for column in text_columns:
    df[column] = df[column].str.strip()

print("\n--- TEXT STANDARDIZATION COMPLETED ---")

for column in text_columns:
    print(f"\n{column}")
    print(df[column].unique())


# Final Data Quality Validation

print("\n--- FINAL DATA QUALITY REPORT ---")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nMissing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nCloud Provider Counts:")
print(df["cloud_provider"].value_counts())

print("\nData Types:")
print(df.dtypes)

print("\n--- VALIDATION COMPLETED ---")


# Export Final Validated Dataset

validated_file = output_folder / "cloud_dataset_validated.csv"

df.to_csv(validated_file, index=False)

print("\n--- FINAL DATASET EXPORTED ---")
print("File Name:", validated_file.name)
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Export Status: Successful")
