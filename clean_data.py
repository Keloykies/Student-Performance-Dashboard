
import pandas as pd
import os

# Get the folder where this Python file is located
folder = os.path.dirname(os.path.abspath(__file__))

# Load the original dataset
csv_path = os.path.join(folder, "StudentsPerformance.csv")
df = pd.read_csv(csv_path)

print("=" * 50)
print("DATA CLEANING PROCESS")
print("=" * 50)

# 1. Check and remove missing values
print("\n1. Checking missing values...")
print("Missing values before cleaning:", df.isnull().sum().sum())

df = df.dropna()

# 2. Check and remove duplicate records
print("\n2. Checking duplicate records...")
print("Duplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

# 3. Clean categorical text formatting
print("\n3. Cleaning categorical values...")

categorical_columns = df.select_dtypes(include=["str"]).columns

for column in categorical_columns:
    df[column] = df[column].str.strip().str.lower()

# 4. Validate score ranges
print("\n4. Validating examination scores...")

score_columns = [
    "math score",
    "reading score",
    "writing score"
]

for column in score_columns:
    invalid = df[~df[column].between(0, 100)]

    print(f"{column}: {len(invalid)} invalid scores")

# 5. Save cleaned dataset
output_path = os.path.join(folder, "StudentsPerformance_Cleaned.csv")

df.to_csv(output_path, index=False)

print("\n" + "=" * 50)
print("CLEANING COMPLETED")
print("=" * 50)

print("Final rows:", len(df))
print("Final columns:", len(df.columns))
print("Cleaned dataset saved as:")
print(output_path)
