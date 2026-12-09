
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("student_habits_performance_cleaned.csv")

print("===== CLEANED DATASET REPORT =====")

# Dataset size
print("\nDataset Shape:")
print(df.shape)

# Data types
print("\nColumn Data Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Check parental education categories
print("\nParental Education Levels:")
print(df["parental_education_level"].value_counts())

# Numerical summary
print("\nNumerical Summary:")
print(df.describe())

print("\nVerification completed!")
