import streamlit as st

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="EduPro Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# =========================
# HEADER
# =========================

st.title("📊 EduPro Analytics Dashboard")

st.markdown("""
### Instructor Performance & Course Quality Evaluation

Interactive Analytics Dashboard developed using **Python, Pandas, Matplotlib, and Streamlit**.
""")

st.info(
    "This dashboard provides insights into instructor performance, course quality, expertise trends, KPI metrics, and enrollment patterns."
)

# =========================
# PROJECT OVERVIEW
# =========================

st.header("📌 Project Overview")

st.write("""
The objective of this project is to evaluate instructor effectiveness,
course quality, and the relationship between teaching experience,
ratings, and enrollments on the EduPro online learning platform.
""")

# =========================
# DASHBOARD FEATURES
# =========================

st.header("🚀 Dashboard Features")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ✅ Instructor Performance Analysis

    ✅ Course Quality Evaluation

    ✅ Expertise Analysis
    """)

with col2:
    st.markdown("""
    ✅ KPI Monitoring

    ✅ Enrollment Analysis

    ✅ Interactive Visualizations
    """)

# =========================
# KPI PREVIEW
# =========================

st.header("📊 Key Performance Indicators")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("⭐ Avg Teacher Rating", "3.12")

with col2:
    st.metric("📚 Avg Course Rating", "3.10")

with col3:
    st.metric("📈 Experience Impact", "0.598")

# =========================
# INSIGHTS
# =========================

st.header("💡 Key Insights")

st.success("""
• Marketing instructors achieved the highest ratings.

• Machine Learning instructors performed strongly.

• Experience positively impacts instructor ratings.

• Highly rated instructors attract more enrollments.
""")

# =========================
# FOOTER
# =========================

st.markdown("---")

st.caption("EduPro Analytics Project | BCA Internship Project | 2026")