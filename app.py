
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Habits Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

[data-testid="stSidebar"] {
    background-color: #172B4D;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #172B4D;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E3E8F0;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD CLEANED DATASET
# ==========================================

DATA_PATH = Path(__file__).parent / "student_habits_performance_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    # Convert numerical columns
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
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Replace missing parental education labels
    df["parental_education_level"] = (
        df["parental_education_level"].fillna("Unknown")
    )

    return df


try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "Cleaned CSV file not found. "
        "Please place student_habits_performance_cleaned.csv "
        "in the same folder as app.py."
    )
    st.stop()

# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

st.title("📊 Student Habits vs. Academic Performance")

st.markdown("""
Explore how students' daily habits and personal characteristics
are associated with their academic performance.
""")

st.caption("Dataset: Student Habits vs Academic Performance | 1,000 student records")

# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")
st.sidebar.markdown("Filter the student records below.")

gender_options = sorted(df["gender"].dropna().unique().tolist())

selected_gender = st.sidebar.multiselect(
    "Gender",
    options=gender_options,
    default=gender_options
)

job_options = sorted(df["part_time_job"].dropna().unique().tolist())

selected_job = st.sidebar.multiselect(
    "Part-time Job",
    options=job_options,
    default=job_options
)

diet_options = sorted(df["diet_quality"].dropna().unique().tolist())

selected_diet = st.sidebar.multiselect(
    "Diet Quality",
    options=diet_options,
    default=diet_options
)

internet_options = sorted(
    df["internet_quality"].dropna().unique().tolist()
)

selected_internet = st.sidebar.multiselect(
    "Internet Quality",
    options=internet_options,
    default=internet_options
)

min_age = int(df["age"].min())
max_age = int(df["age"].max())

selected_age = st.sidebar.slider(
    "Age Range",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)

# Apply filters
filtered_df = df[
    (df["gender"].isin(selected_gender)) &
    (df["part_time_job"].isin(selected_job)) &
    (df["diet_quality"].isin(selected_diet)) &
    (df["internet_quality"].isin(selected_internet)) &
    (df["age"].between(selected_age[0], selected_age[1]))
]

if filtered_df.empty:
    st.warning("No student records match your selected filters.")
    st.stop()

st.sidebar.divider()
st.sidebar.write(f"Filtered records: {len(filtered_df):,}")

# ==========================================
# 6. KPI CARDS
# ==========================================

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Students",
        f"{len(filtered_df):,}"
    )

with col2:
    st.metric(
        "Average Exam Score",
        f"{filtered_df['exam_score'].mean():.2f}"
    )

with col3:
    st.metric(
        "Average Study Hours",
        f"{filtered_df['study_hours_per_day'].mean():.2f} hrs"
    )

with col4:
    st.metric(
        "Average Attendance",
        f"{filtered_df['attendance_percentage'].mean():.2f}%"
    )

st.divider()

# ==========================================
# 7. GUIDING ANALYTICAL QUESTIONS
# ==========================================

st.subheader("Research Questions")

st.markdown("""
1. Is daily study time associated with students' exam scores?
2. How are social media and Netflix usage associated with academic performance?
3. How do average exam scores differ across student characteristics?
4. Which numerical variables have the strongest correlations with exam scores?
""")

st.divider()

# ==========================================
# 8. SCATTER PLOT
# ==========================================

st.subheader("1. Study Hours vs. Exam Scores")

fig1 = px.scatter(
    filtered_df,
    x="study_hours_per_day",
    y="exam_score",
    color="gender",
    trendline="ols",
    hover_data=["age", "attendance_percentage"],
    labels={
        "study_hours_per_day": "Study Hours per Day",
        "exam_score": "Exam Score",
        "gender": "Gender"
    },
    title="Relationship Between Study Time and Exam Performance"
)

fig1.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white"
)

st.plotly_chart(fig1, use_container_width=True)

st.caption(
    "Each point represents a student. The trendline summarizes "
    "the overall linear relationship."
)

# ==========================================
# 9. EXAM SCORE DISTRIBUTION
# ==========================================

st.subheader("2. Exam Score Distribution")

fig2 = px.histogram(
    filtered_df,
    x="exam_score",
    nbins=20,
    labels={"exam_score": "Exam Score"},
    title="Distribution of Student Exam Scores"
)

fig2.update_traces(marker_line_width=1)

fig2.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    yaxis_title="Number of Students"
)

st.plotly_chart(fig2, use_container_width=True)

# ==========================================
# 10. GENDER COMPARISON
# ==========================================

st.subheader("3. Average Exam Score by Gender")

gender_scores = (
    filtered_df.groupby("gender", as_index=False)["exam_score"]
    .mean()
)

fig3 = px.bar(
    gender_scores,
    x="gender",
    y="exam_score",
    text_auto=".2f",
    labels={
        "gender": "Gender",
        "exam_score": "Average Exam Score"
    },
    title="Average Exam Score Across Gender Groups"
)

fig3.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    yaxis_range=[0, 100]
)

st.plotly_chart(fig3, use_container_width=True)

# ==========================================
# 11. DIET QUALITY COMPARISON
# ==========================================

st.subheader("4. Average Exam Score by Diet Quality")

diet_scores = (
    filtered_df.groupby("diet_quality", as_index=False)["exam_score"]
    .mean()
    .sort_values("exam_score", ascending=False)
)

fig4 = px.bar(
    diet_scores,
    x="diet_quality",
    y="exam_score",
    text_auto=".2f",
    labels={
        "diet_quality": "Diet Quality",
        "exam_score": "Average Exam Score"
    },
    title="Average Exam Score Across Diet Quality Groups"
)

fig4.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    yaxis_range=[0, 100]
)

st.plotly_chart(fig4, use_container_width=True)

# ==========================================
# 12. CORRELATION HEATMAP
# ==========================================

st.subheader("5. Numerical Correlation Heatmap")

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

correlation_matrix = filtered_df[numeric_columns].corr()

fig5 = px.imshow(
    correlation_matrix,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    aspect="auto",
    title="Correlation Between Numerical Variables"
)

fig5.update_layout(
    paper_bgcolor="white",
    coloraxis_colorbar_title="Pearson r"
)

st.plotly_chart(fig5, use_container_width=True)

st.caption(
    "Correlation ranges from -1 to +1. Positive values indicate "
    "positive associations, while negative values indicate "
    "negative associations. Correlation does not prove causation."
)

# ==========================================
# 13. DATASET INFORMATION
# ==========================================

st.divider()
st.subheader("Dataset Information")

with st.expander("View Dataset Details"):
    st.write("Dataset dimensions:", df.shape)
    st.write("Filtered records:", len(filtered_df))
    st.write("Missing values in cleaned dataset:")
    st.dataframe(df.isnull().sum().rename("Missing Values"))

    st.write("Data types:")
    st.dataframe(
        df.dtypes.astype(str).rename("Data Type")
    )

    st.write("Descriptive statistics:")
    st.dataframe(df.describe().round(2))

with st.expander("View Filtered Student Records"):
    st.dataframe(filtered_df, use_container_width=True)

# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "Student Habits vs. Academic Performance | "
    "Interactive Data Visualization Project"
)
