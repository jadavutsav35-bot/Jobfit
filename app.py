
import streamlit as st
import pandas as pd
import json

from database import init_db, save_analysis, get_history
from analyzer import (
    extract_resume_text,
    extract_skills,
    calculate_match_score
)
from recommendations import generate_recommendations


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="JobFit | Resume Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# ==================================================
# CUSTOM CSS - DARK PREMIUM THEME
# ==================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #080d1b;
    color: #f1f5f9;
}

.block-container {
    padding-top: 0.8rem !important;
    padding-bottom: 3rem !important;
    max-width: 1250px;
}

/* Hide default top header background */
header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Typography */
html, body, [class*="css"] {
    font-family: "Segoe UI", sans-serif;
}

h1, h2, h3, h4 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label, li {
    color: #cbd5e1;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0d1528;
    border-right: 1px solid #263653;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* Hero section */
.hero {
    background: linear-gradient(
        120deg,
        #312e81,
        #1d4ed8,
        #6d28d9
    );
    padding: 38px;
    border-radius: 20px;
    margin-bottom: 30px;
    box-shadow: 0 12px 35px rgba(59, 130, 246, .2);
}

.hero h1 {
    color: #ffffff !important;
    font-size: 44px;
    font-weight: 800;
}

.hero p {
    color: #e0e7ff !important;
    font-size: 17px;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(145deg, #172746, #101a30);
    border: 1px solid #34496d;
    border-radius: 18px;
    padding: 24px;
    min-height: 125px;
}

.metric-label {
    color: #a5b4fc !important;
    font-size: 14px;
}

.metric-value {
    color: #ffffff !important;
    font-size: 34px;
    font-weight: 800;
    margin-top: 10px;
}

/* Input fields */
.stTextArea textarea {
    background: #111d35 !important;
    color: #ffffff !important;
    border: 1px solid #394d70 !important;
    border-radius: 12px !important;
}

.stTextArea textarea::placeholder {
    color: #94a3b8 !important;
}

[data-testid="stFileUploader"] {
    background: #111d35;
    border: 1px dashed #6366f1;
    border-radius: 14px;
    padding: 16px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white !important;
    border: none;
    border-radius: 11px;
    font-weight: 700;
    min-height: 45px;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(90deg, #6366f1, #9333ea);
    color: white !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #111d35;
    border: 1px solid #34496d;
    border-radius: 13px;
}

[data-testid="stExpander"] summary {
    color: #f8fafc !important;
}

/* Data table */
[data-testid="stDataFrame"] {
    border: 1px solid #34496d;
    border-radius: 12px;
}

/* Progress bar */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #4f46e5, #a855f7);
}

/* Metrics */
[data-testid="stMetric"] {
    background: #172746;
    border: 1px solid #34496d;
    border-radius: 14px;
    padding: 16px;
}

/* Captions */
.stCaption {
    color: #94a3b8 !important;
}

/* Divider */
hr {
    border-color: #263653 !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🎯 JobFit")

    st.caption("SMART RESUME INTELLIGENCE")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Analysis History",
            "About JobFit"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Project Information")

    st.caption("Version 1.0")
    st.caption("Built using Python & Streamlit")


# ==================================================
# HERO HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <h1>🎯 JobFit</h1>
    <p>AI-Powered Resume & Job Description Matcher</p>
    <p>Discover your strengths. Identify skill gaps. Build your career.</p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# DASHBOARD PAGE
# ==================================================

if page == "Dashboard":

    st.header("Resume Intelligence Dashboard")

    st.caption(
        "Analyze your resume against your target job requirements."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📄 Upload Resume")

        uploaded_file = st.file_uploader(
            "Choose your PDF resume",
            type=["pdf"]
        )

    with col2:

        st.subheader("💼 Job Description")

        job_description = st.text_area(
            "Paste job description",
            height=190,
            placeholder="Paste job requirements and skills here..."
        )

    st.write("")

    if st.button(
        "🚀 Analyze My Resume",
        use_container_width=True
    ):

        if uploaded_file is None:

            st.warning("Please upload your resume PDF.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            try:

                with st.spinner("Analyzing your resume..."):

                    # Extract resume text
                    resume_text = extract_resume_text(uploaded_file)

                    if not resume_text.strip():

                        st.error(
                            "No readable text found in this PDF. "
                            "Please upload a text-based PDF."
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

                    # Save analysis
                    save_analysis(
                        uploaded_file.name,
                        score,
                        matched_skills,
                        missing_skills
                    )

                st.success("Analysis completed successfully!")

                # Results
                st.divider()

                st.header("📊 Analysis Results")

                m1, m2, m3 = st.columns(3)

                with m1:

                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            Resume Match Score
                        </div>
                        <div class="metric-value">
                            {score:.2f}%
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                with m2:

                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            Matched Skills
                        </div>
                        <div class="metric-value">
                            {len(matched_skills)}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                with m3:

                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">
                            Missing Skills
                        </div>
                        <div class="metric-value">
                            {len(missing_skills)}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                st.write("")

                st.progress(
                    max(0.0, min(float(score) / 100, 1.0))
                )

                st.caption(
                    "The score measures text similarity using "
                    "TF-IDF and cosine similarity. "
                    "It is not a hiring probability."
                )

                # Skills chart
                st.divider()

                st.subheader("📈 Skills Comparison")

                chart_data = pd.DataFrame({
                    "Category": [
                        "Matched Skills",
                        "Missing Skills"
                    ],
                    "Count": [
                        len(matched_skills),
                        len(missing_skills)
                    ]
                })

                st.bar_chart(
                    chart_data,
                    x="Category",
                    y="Count",
                    color="#818cf8",
                    horizontal=True
                )

                # Skill details
                st.divider()

                left, right = st.columns(2)

                with left:

                    st.subheader("✅ Matched Skills")

                    if matched_skills:

                        for skill in matched_skills:
                            st.success(skill.title())

                    else:

                        st.info("No matching skills detected.")

                with right:

                    st.subheader("📌 Missing Skills")

                    if missing_skills:

                        for skill in missing_skills:
                            st.warning(skill.title())

                    else:

                        st.info("No missing skills detected.")

                # Smart recommendations
                st.divider()

                st.header("💡 Smart Career Recommendations")

                if missing_skills:

                    recommendations = generate_recommendations(
                        missing_skills
                    )

                    for item in recommendations:

                        with st.expander(
                            f"📌 {item['skill']} - Improvement Plan"
                        ):

                            st.markdown("**📚 What to learn**")

                            st.write(item["learn"])

                            st.markdown("**🛠️ Suggested project**")

                            st.write(item["project"])

                else:

                    st.success(
                        "All detected job description skills "
                        "are present in your resume."
                    )

                # Resume skills
                st.divider()

                st.subheader("🔍 Skills Found in Your Resume")

                st.write(
                    ", ".join(
                        skill.title()
                        for skill in resume_skills
                    )
                    or "No predefined skills detected."
                )

                # Download report
                report = f"""
JOBFIT - RESUME ANALYSIS REPORT

Resume: {uploaded_file.name}

Match Score: {score:.2f}%

Matched Skills:
{', '.join(matched_skills)}

Missing Skills:
{', '.join(missing_skills)}

Resume Skills:
{', '.join(resume_skills)}

Note: Match score represents text similarity,
not hiring probability.
"""

                st.divider()

                st.download_button(
                    label="⬇️ Download Analysis Report",
                    data=report,
                    file_name="JobFit_Report.txt",
                    mime="text/plain"
                )

            except Exception as e:

                st.error(f"Analysis failed: {e}")


# ==================================================
# ANALYSIS HISTORY PAGE
# ==================================================

elif page == "Analysis History":

    st.header("📚 Analysis History")

    st.caption(
        "Review your previously saved resume analyses."
    )

    history = get_history()

    if history:

        history_data = []

        for record in history:

            history_data.append({
                "ID": record[0],
                "Resume": record[1],
                "Match Score": f"{record[2]:.2f}%",
                "Matched Skills": ", ".join(
                    json.loads(record[3])
                ),
                "Missing Skills": ", ".join(
                    json.loads(record[4])
                ),
                "Date": record[5]
            })

        df = pd.DataFrame(history_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No previous analyses found.")


# ==================================================
# ABOUT PAGE
# ==================================================

elif page == "About JobFit":

    st.header("About JobFit")

    st.markdown("""
    <div class="metric-card">
        <h2>🎯 Your Resume Intelligence Platform</h2>
        <p>
        JobFit compares resume content with job descriptions,
        identifies relevant skills and highlights potential skill gaps.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.subheader("⚙️ Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - Scikit-learn
    - TF-IDF and Cosine Similarity
    - SQLite
    - Pandas
    - PyPDF
    """)

    st.divider()

    st.subheader("🚀 Key Features")

    st.write("""
    - PDF Resume Extraction
    - Skill Matching
    - Text Similarity Score
    - Smart Rule-Based Recommendations
    - Analysis History
    - Downloadable Reports
    """)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "JobFit v1.0 | Built with Python, Streamlit, Scikit-learn and SQLite"
)
