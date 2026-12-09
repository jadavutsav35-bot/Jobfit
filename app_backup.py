from database import init_db, save_analysis, get_history
import json

from recommendations import generate_recommendations
import pandas as pd
import streamlit as st
from analyzer import (
    extract_resume_text,
    extract_skills,
    calculate_match_score
)

# Page configuration
st.set_page_config(
    page_title="JobFit | AI Resume Matcher",
    page_icon="🎯",
    layout="wide"
)
init_db()

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #172554, #2563eb);
    padding: 30px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 38px;
}
.hero p {
    color: #dbeafe;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>🎯 JobFit</h1>
    <p>AI-Powered Resume & Job Description Matcher</p>
    <p>Discover your skills match and improve your career opportunities.</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎯 JobFit")
    st.write("Resume Intelligence Platform")
    st.divider()
    st.info("Upload your resume and compare it with your target job.")
    st.caption("Built with Python, NLP and Streamlit")

# Main interface
st.header("Resume Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

with col2:
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=220,
        placeholder="Paste the required skills, qualifications and job responsibilities..."
    )

# Analysis button
st.divider()

if st.button("🚀 Analyze My Resume", use_container_width=True):

    if uploaded_file is None:
        st.warning("Please upload a resume PDF.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            with st.spinner("Analyzing your resume..."):

                # Extract resume text
                resume_text = extract_resume_text(uploaded_file)

                if not resume_text.strip():
                    st.error(
                        "No readable text found. "
                        "Please upload a text-based PDF resume."
                    )
                    st.stop()

                # Extract skills
                resume_skills = extract_skills(resume_text)
                job_skills = extract_skills(job_description)

                # Compare skills
                matched_skills = [
                    skill for skill in job_skills
                    if skill in resume_skills
                ]

                missing_skills = [
                    skill for skill in job_skills
                    if skill not in resume_skills
                ]

                # Calculate similarity
                score = calculate_match_score(
                    resume_text,
                    job_description
                )
                # Save analysis in database
                save_analysis(
                    uploaded_file.name,
                    score,
                    matched_skills,
                    missing_skills
                )

            st.success("Resume analysis completed!")

            # Results
            st.header("📊 Analysis Results")

            m1, m2, m3 = st.columns(3)

            m1.metric("Resume Match Score", f"{score}%")
            m2.metric("Matched Skills", len(matched_skills))
            m3.metric("Missing Skills", len(missing_skills))

            # Skills comparison chart
            st.subheader("📈 Skills Comparison")

            chart_data = pd.DataFrame({
            "Skills": ["Matched Skills", "Missing Skills"],
            "Count": [len(matched_skills), len(missing_skills)]
            })

            st.bar_chart(chart_data.set_index("Skills"))
            st.progress(score / 100)

            st.caption(
                "Match score represents text similarity using "
                "TF-IDF and cosine similarity, not hiring probability."
            )

            # Skills analysis
            st.divider()
            left, right = st.columns(2)

            with left:
                st.subheader("✅ Matched Skills")

                if matched_skills:
                    for skill in matched_skills:
                        st.write(f"🟢 {skill.title()}")
                else:
                    st.write("No matching skills detected.")

            with right:
                st.subheader("📌 Missing Skills")

                if missing_skills:
                    for skill in missing_skills:
                        st.write(f"🔴 {skill.title()}")
                else:
                    st.write("No missing skills detected.")

            
           
            # Smart Recommendations
            st.divider()
            st.header("💡 Smart Career Recommendations")

            if missing_skills:
                recommendations = generate_recommendations(missing_skills)

                st.write(
                 "Here are some learning suggestions and project ideas "
                 "based on the skills missing from your resume."
                )

                for item in recommendations:
                    with st.expander(f"📌 {item['skill']} - Improvement Plan"):
                       st.markdown("**📚 What to learn:**")
                       st.write(item["learn"])

                       st.markdown("**🛠️ Suggested project:**")
                       st.write(item["project"])

            else:
                st.success(
                    "All detected job description skills are present "
                    "in your resume!"
               )


            # Resume keywords
            st.divider()
            st.subheader("🔍 Skills Found in Your Resume")

            st.write(", ".join(
                skill.title() for skill in resume_skills
            ) or "No predefined skills detected.")

            # Download report
            report = f"""
JOBFIT - RESUME ANALYSIS REPORT

Match Score: {score}%

Matched Skills:
{', '.join(matched_skills)}

Missing Skills:
{', '.join(missing_skills)}

Resume Skills:
{', '.join(resume_skills)}

Note: The score represents text similarity,
not hiring probability.
"""

            st.download_button(
                label="⬇️ Download Analysis Report",
                data=report,
                file_name="JobFit_Report.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Analysis failed: {e}")

# Footer
st.divider()

st.caption(
    "JobFit | Built using Python, Streamlit, "
    "Scikit-learn and NLP"
)

st.divider()
st.header("📚 Previous Analysis History")

history = get_history()

if history:
    history_data = []

    for record in history:
        history_data.append({
            "ID": record[0],
            "Resume": record[1],
            "Match Score": f"{record[2]:.2f}%",
            "Matched Skills": ", ".join(json.loads(record[3])),
            "Missing Skills": ", ".join(json.loads(record[4])),
            "Date": record[5]
        })

    df = pd.DataFrame(history_data)
    st.dataframe(df, use_container_width=True, hide_index=True)

else:
    st.info("No previous analyses found.")