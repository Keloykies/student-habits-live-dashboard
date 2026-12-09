
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("student_habits_performance_cleaned.csv")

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

print("===== OUTLIER ANALYSIS =====")

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print("\nColumn:", column)
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Number of potential outliers:", len(outliers))

    if len(outliers) > 0:
        print("Unusual values:")
        print(outliers[column].tolist())

print("\nOutlier analysis completed!")
