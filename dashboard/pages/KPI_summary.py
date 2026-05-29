import streamlit as st

# KPI VALUES

avg_teacher_rating = 3.12
avg_course_rating = 3.10
experience_impact = 0.598
rating_consistency = 0.95
enrollment_influence = 166.67

# PAGE TITLE

st.title("📊 KPI Summary Dashboard")

st.markdown("""
### EduPro Instructor Performance & Course Quality Evaluation

This dashboard presents key performance indicators derived from the EduPro dataset.
""")

st.divider()

# KPI CARDS

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "⭐ Avg Teacher Rating",
        f"{avg_teacher_rating:.2f}"
    )

with col2:
    st.metric(
        "📚 Avg Course Rating",
        f"{avg_course_rating:.2f}"
    )

with col3:
    st.metric(
        "📈 Experience Impact",
        f"{experience_impact:.3f}"
    )

col4, col5 = st.columns(2)

with col4:
    st.metric(
        "🎯 Rating Consistency",
        f"{rating_consistency:.2f}"
    )

with col5:
    st.metric(
        "👨‍🏫 Enrollment Influence",
        f"{enrollment_influence:.2f}"
    )

st.divider()

st.subheader("📌 Key Insights")

st.success("""
• Teaching experience positively influences instructor ratings.

• Marketing and Machine Learning instructors achieved the highest ratings.

• Highly rated instructors attracted significantly more enrollments.

• Course quality and instructor effectiveness are strongly connected.
""")