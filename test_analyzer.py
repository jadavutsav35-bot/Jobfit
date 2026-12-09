
from analyzer import extract_skills, calculate_match_score

resume = """
I know Python, SQL, Pandas,
Machine Learning and Data Analysis.
"""

job = """
We need a Python developer with SQL,
Machine Learning, Data Analysis
and JavaScript knowledge.
"""

# Extract skills
skills = extract_skills(resume)

print("Resume Skills:", skills)

# Calculate similarity
score = calculate_match_score(resume, job)

print("Match Score:", score, "%")
