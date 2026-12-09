
import pandas as pd

# 1. Load the original dataset
df = pd.read_csv("student_habits_performance.csv")

print("BEFORE CLEANING")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Clean numerical columns
numeric_columns = [
    "age",
    "study_hours_per_day",
    "social_media_hours",
    "netflix_hours",
    "attendance_percentage",
    "sleep_hours",
    "exercise_frequency",
    "mental_health_rating",
    "exam_score"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# 4. Clean categorical columns
categorical_columns = [
    "gender",
    "part_time_job",
    "diet_quality",
    "parental_education_level",
    "internet_quality",
    "extracurricular_participation"
]

for column in categorical_columns:
    df[column] = df[column].astype("string").str.strip()

# 5. Handle missing parental education values
df["parental_education_level"] = (
    df["parental_education_level"].fillna("Unknown")
)

# 6. Check remaining missing values
print("\nAFTER CLEANING")
print("\nMissing Values:")
print(df.isnull().sum())

# 7. Save the cleaned dataset
df.to_csv(
    "student_habits_performance_cleaned.csv",
    index=False
)

print("\nCleaning completed!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Duplicates:", df.duplicated().sum())
print("Saved as: student_habits_performance_cleaned.csv")
