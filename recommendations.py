
def generate_recommendations(missing_skills):
    recommendations = {
        "python": {
            "learn": "Python basics, OOP, functions and file handling",
            "project": "Build a Python automation tool"
        },
        "sql": {
            "learn": "Joins, subqueries, GROUP BY and database queries",
            "project": "Build a Student Management System"
        },
        "machine learning": {
            "learn": "Regression, classification and model evaluation",
            "project": "Build a House Price Prediction model"
        },
        "javascript": {
            "learn": "DOM, ES6, promises and asynchronous JavaScript",
            "project": "Build an interactive web application"
        },
        "html": {
            "learn": "Semantic HTML and accessible web structure",
            "project": "Build a personal portfolio website"
        },
        "css": {
            "learn": "Flexbox, Grid, responsive design and animations",
            "project": "Build a responsive landing page"
        },
        "cybersecurity": {
            "learn": "Networking fundamentals, security concepts and Linux",
            "project": "Create a basic network security awareness guide"
        },
        "linux": {
            "learn": "Linux commands, file permissions and shell basics",
            "project": "Create a Linux system information script"
        },
        "data analysis": {
            "learn": "Data cleaning, pandas and exploratory data analysis",
            "project": "Analyze a real-world dataset"
        },
        "machine learning": {
            "learn": "Regression, classification and model evaluation",
            "project": "Build a House Price Prediction model"
        }
    }

    results = []

    for skill in missing_skills:
        skill_lower = skill.lower()

        suggestion = recommendations.get(
            skill_lower,
            {
                "learn": f"Study the fundamentals and practical use of {skill}",
                "project": f"Build a small project using {skill}"
            }
        )

        results.append({
            "skill": skill.title(),
            "learn": suggestion["learn"],
            "project": suggestion["project"]
        })

    return results
