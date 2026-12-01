
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# USE THIS COMMAND TO RUN THE APP: streamlit run app.py
# & 'C:\Program Files\Python314\python.exe' -m streamlit run 'C:\Users\admin\OneDrive\Desktop\PYTHON\StudentPerformanceDashboard\app.py'

# USE THIS COMMAND TO INSTALL REQUIRED LIBRARIES:
# & 'C:\Program Files\Python314\python.exe' -m pip install pandas streamlit plotly

# CHECK IF ALREADY INSTALLED:
# & 'C:\Program Files\Python314\python.exe' -m pip show pandas streamlit plotly

#PRESS Ctrl + C to stop the Streamlit server in the terminal after running the app.

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS DESIGN
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.dashboard-header {
    background: linear-gradient(135deg, #14213D, #274C77);
    padding: 30px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}

.dashboard-header h1 {
    color: white;
    font-size: 32px;
    margin-bottom: 8px;
}

.dashboard-header p {
    color: #DCE6F1;
    font-size: 15px;
    margin-bottom: 0;
}

.section-title {
    color: #14213D;
    font-size: 22px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 15px;
}

div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E3E8EF;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #526174;
}

div[data-testid="stMetricValue"] {
    color: #14213D;
}

.insight-card {
    background-color: white;
    border-left: 5px solid #3A86A8;
    padding: 18px;
    border-radius: 10px;
    margin-bottom: 12px;
    color: #263445;
}

.footer {
    text-align: center;
    color: #718096;
    font-size: 13px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD DATASET
# ==========================================

folder = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(
    folder,
    "StudentsPerformance_Cleaned.csv"
)

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

try:
    df = load_data(csv_path)
except FileNotFoundError:
    st.error("Cleaned dataset not found. Run clean_data.py first.")
    st.stop()


# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

st.markdown("""
<div class="dashboard-header">
    <h1>📊 Student Performance Analytics</h1>
    <p>
        Explore examination results, compare student groups,
        and discover relationships between academic subjects.
    </p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Dataset: Students Performance in Exams | "
    "Source: Kaggle | Total original records: {:,}".format(len(df))
)



# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Controls")

st.sidebar.markdown(
    "Use the filters below to explore different student groups."
)

st.sidebar.divider()

# Reset function
def reset_filters():
    st.session_state.gender_filter = "All"
    st.session_state.preparation_filter = "All"

# Initialize filter values
if "gender_filter" not in st.session_state:
    st.session_state.gender_filter = "All"

if "preparation_filter" not in st.session_state:
    st.session_state.preparation_filter = "All"

# Get available options
gender_options = ["All"] + sorted(
    df["gender"].unique().tolist()
)

preparation_options = ["All"] + sorted(
    df["test preparation course"].unique().tolist()
)

# Gender filter
selected_gender = st.sidebar.selectbox(
    "Gender",
    gender_options,
    key="gender_filter"
)

# Test preparation filter
selected_preparation = st.sidebar.selectbox(
    "Test Preparation Course",
    preparation_options,
    key="preparation_filter"
)

# Reset button using callback
st.sidebar.button(
    "Reset All Filters",
    use_container_width=True,
    on_click=reset_filters
)

st.sidebar.divider()

st.sidebar.caption(
    "Select All to view the complete dataset."
)



# ==========================================
# 6. FILTER DATA
# ==========================================

filtered_df = df.copy()

if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["gender"] == selected_gender
    ]

if selected_preparation != "All":
    filtered_df = filtered_df[
        filtered_df["test preparation course"]
        == selected_preparation
    ]

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()


# ==========================================
# 7. KPI CALCULATIONS
# ==========================================

total_students = len(filtered_df)

average_math = filtered_df["math score"].mean()
average_reading = filtered_df["reading score"].mean()
average_writing = filtered_df["writing score"].mean()

st.markdown(
    '<div class="section-title">Key Performance Indicators</div>',
    unsafe_allow_html=True
)

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Total Students",
    f"{total_students:,}",
    help="Number of student records after applying filters."
)

k2.metric(
    "Average Math",
    f"{average_math:.2f}",
    help="Mean mathematics examination score."
)

k3.metric(
    "Average Reading",
    f"{average_reading:.2f}",
    help="Mean reading examination score."
)

k4.metric(
    "Average Writing",
    f"{average_writing:.2f}",
    help="Mean writing examination score."
)

st.divider()


# ==========================================
# 8. COMMON CHART SETTINGS
# ==========================================

chart_template = "plotly_white"

subject_colors = {
    "math score": "#3A86A8",
    "reading score": "#F4A261",
    "writing score": "#52796F"
}

score_columns = [
    "math score",
    "reading score",
    "writing score"
]


# ==========================================
# 9. GENDER COMPARISON
# ==========================================

st.markdown(
    '<div class="section-title">Academic Performance Analysis</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:

    st.subheader("1. Average Scores by Gender")

    gender_scores = (
        filtered_df
        .groupby("gender")[score_columns]
        .mean()
        .reset_index()
    )

    gender_chart = px.bar(
        gender_scores,
        x="gender",
        y=score_columns,
        barmode="group",
        labels={
            "gender": "Gender",
            "value": "Average Score",
            "variable": "Subject"
        },
        color_discrete_map=subject_colors,
        template=chart_template
    )

    gender_chart.update_layout(
        legend_title="Subject",
        yaxis_title="Average Score",
        xaxis_title="Gender",
        yaxis_range=[0, 100],
        margin=dict(t=20, b=20)
    )

    st.plotly_chart(
        gender_chart,
        use_container_width=True
    )


# ==========================================
# 10. TEST PREPARATION COMPARISON
# ==========================================

with right:

    st.subheader("2. Scores by Test Preparation")

    preparation_scores = (
        filtered_df
        .groupby("test preparation course")[score_columns]
        .mean()
        .reset_index()
    )

    preparation_chart = px.bar(
        preparation_scores,
        x="test preparation course",
        y=score_columns,
        barmode="group",
        labels={
            "test preparation course": "Test Preparation",
            "value": "Average Score",
            "variable": "Subject"
        },
        color_discrete_map=subject_colors,
        template=chart_template
    )

    preparation_chart.update_layout(
        legend_title="Subject",
        yaxis_title="Average Score",
        xaxis_title="Test Preparation",
        yaxis_range=[0, 100],
        margin=dict(t=20, b=20)
    )

    st.plotly_chart(
        preparation_chart,
        use_container_width=True
    )


# ==========================================
# 11. PARENTAL EDUCATION ANALYSIS
# ==========================================

st.subheader("3. Average Scores by Parental Education")

parental_scores = (
    filtered_df
    .groupby("parental level of education")[score_columns]
    .mean()
    .reset_index()
)

education_order = [
    "some high school",
    "high school",
    "some college",
    "associate's degree",
    "bachelor's degree",
    "master's degree"
]

parental_chart = px.bar(
    parental_scores,
    x="parental level of education",
    y=score_columns,
    barmode="group",
    category_orders={
        "parental level of education": education_order
    },
    labels={
        "parental level of education": "Parental Education",
        "value": "Average Score",
        "variable": "Subject"
    },
    color_discrete_map=subject_colors,
    template=chart_template
)

parental_chart.update_layout(
    legend_title="Subject",
    xaxis_title="Parental Education",
    yaxis_title="Average Score",
    yaxis_range=[0, 100],
    xaxis_tickangle=-25
)

st.plotly_chart(
    parental_chart,
    use_container_width=True
)


# ==========================================
# 12. CORRELATION HEATMAP
# ==========================================

st.subheader("4. Examination Score Correlation")

correlation = filtered_df[score_columns].corr()

heatmap = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    labels={
        "x": "Subject",
        "y": "Subject",
        "color": "Correlation"
    },
    template=chart_template
)

heatmap.update_layout(
    coloraxis_colorbar_title="Correlation",
    margin=dict(t=20, b=20)
)

st.plotly_chart(
    heatmap,
    use_container_width=True
)

st.caption(
    "Correlation ranges from -1 to +1. "
    "Positive values indicate that scores tend to increase together. "
    "Correlation does not establish causation."
)




# ==========================================
# 13. SCORE DISTRIBUTION
# ==========================================

st.subheader("5. Examination Score Distribution")

selected_subject = st.selectbox(
    "Select Subject",
    score_columns,
    format_func=lambda x: x.title()
)

# Convert scores to numeric values
score_data = pd.to_numeric(
    filtered_df[selected_subject],
    errors="coerce"
).dropna()

# Identify invalid scores
invalid_scores = score_data[
    (score_data < 0) | (score_data > 100)
]

if not invalid_scores.empty:
    st.warning(
        f"{len(invalid_scores)} score(s) are outside "
        "the valid range of 0–100."
    )

# Keep only valid scores
valid_scores = score_data[
    (score_data >= 0) & (score_data <= 100)
]

# Define fixed score intervals
bins = list(range(0, 101, 10))

labels = [
    "0–10",
    "11–20",
    "21–30",
    "31–40",
    "41–50",
    "51–60",
    "61–70",
    "71–80",
    "81–90",
    "91–100"
]

# Group scores into intervals
score_intervals = pd.cut(
    valid_scores,
    bins=bins,
    labels=labels,
    include_lowest=True,
    right=True
)

# Count students in each interval
distribution_data = (
    score_intervals
    .value_counts(sort=False)
    .reset_index()
)

distribution_data.columns = [
    "Score Range",
    "Number of Students"
]

# Create distribution chart
distribution_chart = px.bar(
    distribution_data,
    x="Score Range",
    y="Number of Students",
    title=f"{selected_subject.title()} Distribution",
    color_discrete_sequence=["#3A86A8"],
    template=chart_template,
    text="Number of Students"
)

# Customize chart appearance
distribution_chart.update_traces(
    textposition="outside",
    cliponaxis=False
)

distribution_chart.update_layout(
    xaxis_title=selected_subject.title(),
    yaxis_title="Number of Students",
    xaxis=dict(
        categoryorder="array",
        categoryarray=labels,
        tickmode="array",
        tickvals=labels,
        ticktext=labels
    ),
    bargap=0.12,
    showlegend=False,
    margin=dict(t=50, b=40)
)

st.plotly_chart(
    distribution_chart,
    use_container_width=True
)

st.caption(
    f"Showing {len(valid_scores):,} valid student scores "
    "grouped into intervals from 0–100."
)


# ==========================================
# 14. AUTOMATIC DATA INSIGHTS
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">Key Analytical Insights</div>',
    unsafe_allow_html=True
)

highest_subject = {
    "Math": average_math,
    "Reading": average_reading,
    "Writing": average_writing
}

best_subject = max(
    highest_subject,
    key=highest_subject.get
)

lowest_subject = min(
    highest_subject,
    key=highest_subject.get
)

insight1 = (
    f"{best_subject} has the highest average score "
    f"({highest_subject[best_subject]:.2f}) "
    f"among the three examination subjects in the selected group."
)

insight2 = (
    f"{lowest_subject} has the lowest average score "
    f"({highest_subject[lowest_subject]:.2f}) "
    f"among the three examination subjects in the selected group."
)

insight3 = (
    f"The dashboard currently analyzes {total_students:,} "
    f"student records based on your selected filters."
)

st.markdown(
    f'<div class="insight-card">📈 <b>Highest Average:</b> {insight1}</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="insight-card">📉 <b>Lowest Average:</b> {insight2}</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="insight-card">👥 <b>Dataset Coverage:</b> {insight3}</div>',
    unsafe_allow_html=True
)

# ==========================================
# 15. DATA PREVIEW
# ==========================================

st.divider()

with st.expander("View Filtered Student Records"):

    st.write(
        f"Showing {total_students:,} of {len(df):,} total records."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Dataset",
        data=csv_data,
        file_name="filtered_student_performance.csv",
        mime="text/csv"
    )


# ==========================================
# 16. FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <b>Student Performance Analytics Dashboard</b><br>
    Introduction to Data Science | Kaggle Dataset<br>
    Built using Python, Pandas, Streamlit, and Plotly
</div>
""", unsafe_allow_html=True)
