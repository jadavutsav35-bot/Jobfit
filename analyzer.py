
from pypdf import PdfReader


def extract_resume_text(pdf_file):
    """
    Extract text from an uploaded PDF resume.
    """

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text.strip()

import re

SKILLS = [
    "python",
    "java",
    "javascript",
    "sql",
    "html",
    "css",
    "react",
    "node.js",
    "express.js",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data analysis",
    "data visualization",
    "pandas",
    "numpy",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "mongodb",
    "mysql",
    "postgresql",
    "git",
    "github",
    "rest api",
    "flask",
    "django",
    "cybersecurity",
    "networking",
    "linux"
]


def extract_skills(text):
    """
    Identify technical skills in text.
    """

    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(resume_text, job_description):
    """
    Calculate text similarity using TF-IDF
    and cosine similarity.
    """

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)
