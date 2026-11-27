
import pandas as pd
import os

# ==========================================
# 1. LOCATE AND LOAD THE DATASET
# ==========================================

# Get the folder where this Python script is located
folder = os.path.dirname(os.path.abspath(__file__))

# Locate the CSV file in the same folder
csv_path = os.path.join(folder, "StudentsPerformance.csv")

# Load the dataset
df = pd.read_csv(csv_path)

print("\n" + "=" * 60)
print("STUDENT PERFORMANCE DATASET ANALYSIS")
print("=" * 60)

print("\nDataset successfully loaded!")
print("File:", csv_path)


# ==========================================
# 2. DISPLAY FIRST FIVE RECORDS
# ==========================================

print("\n" + "=" * 60)
print("1. FIRST FIVE RECORDS")
print("=" * 60)

print(df.head())


# ==========================================
# 3. CHECK DATASET DIMENSIONS
# ==========================================

print("\n" + "=" * 60)
print("2. DATASET SHAPE")
print("=" * 60)

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# ==========================================
# 4. CHECK COLUMN NAMES AND DATA TYPES
# ==========================================

print("\n" + "=" * 60)
print("3. DATASET INFORMATION")
print("=" * 60)

df.info()


# ==========================================
# 5. CHECK MISSING VALUES
# ==========================================

print("\n" + "=" * 60)
print("4. MISSING VALUES")
print("=" * 60)

missing_values = df.isnull().sum()

print(missing_values)

total_missing = missing_values.sum()

print("\nTotal Missing Values:", total_missing)


# ==========================================
# 6. CHECK DUPLICATE RECORDS
# ==========================================

print("\n" + "=" * 60)
print("5. DUPLICATE RECORDS")
print("=" * 60)

duplicates = df.duplicated().sum()

print("Total Duplicate Rows:", duplicates)


# ==========================================
# 7. DESCRIPTIVE STATISTICS
# ==========================================

print("\n" + "=" * 60)
print("6. DESCRIPTIVE STATISTICS")
print("=" * 60)

print(df.describe())


# ==========================================
# 8. CHECK CATEGORICAL VARIABLES
# ==========================================

print("\n" + "=" * 60)
print("7. CATEGORICAL VARIABLES")
print("=" * 60)

categorical_columns = df.select_dtypes(
    include=["str"]
).columns

print("Categorical Columns:", list(categorical_columns))

for column in categorical_columns:

    print(f"\n{column}")

    print(df[column].value_counts())


# ==========================================
# 9. CHECK NUMERICAL VARIABLES
# ==========================================

print("\n" + "=" * 60)
print("8. NUMERICAL VARIABLES")
print("=" * 60)

numerical_columns = df.select_dtypes(
    include=["number"]
).columns

print("Numerical Columns:", list(numerical_columns))

for column in numerical_columns:

    print(f"\n{column}")

    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("Mean:", round(df[column].mean(), 2))
    print("Median:", round(df[column].median(), 2))
    print("Standard Deviation:", round(df[column].std(), 2))


# ==========================================
# 10. OUTLIER DETECTION USING IQR
# ==========================================

print("\n" + "=" * 60)
print("9. OUTLIER DETECTION (IQR METHOD)")
print("=" * 60)

outlier_summary = {}

for column in numerical_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - (1.5 * IQR)
    upper_bound = Q3 + (1.5 * IQR)

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    outlier_summary[column] = len(outliers)

    print(f"\nColumn: {column}")
    print("Q1:", round(Q1, 2))
    print("Q3:", round(Q3, 2))
    print("IQR:", round(IQR, 2))
    print("Lower Bound:", round(lower_bound, 2))
    print("Upper Bound:", round(upper_bound, 2))
    print("Potential Outliers:", len(outliers))


# ==========================================
# 11. CHECK INVALID SCORE VALUES
# ==========================================

print("\n" + "=" * 60)
print("10. SCORE VALIDATION")
print("=" * 60)

score_columns = [
    "math score",
    "reading score",
    "writing score"
]

for column in score_columns:

    invalid_scores = df[
        (df[column] < 0) |
        (df[column] > 100)
    ]

    print(f"\n{column}")
    print("Invalid Scores:", len(invalid_scores))


# ==========================================
# 12. DATASET INSPECTION SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("11. DATASET INSPECTION SUMMARY")
print("=" * 60)

print("Total Records:", len(df))
print("Total Variables:", len(df.columns))
print("Categorical Variables:", len(categorical_columns))
print("Numerical Variables:", len(numerical_columns))
print("Missing Values:", total_missing)
print("Duplicate Records:", duplicates)

print("\nPotential Outliers:")

for column, count in outlier_summary.items():

    print(f"{column}: {count}")

print("\n" + "=" * 60)
print("DATASET INSPECTION COMPLETED")
print("=" * 60)
