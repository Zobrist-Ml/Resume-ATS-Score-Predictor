SKILLS = [
    "python", "java", "sql", "machine learning", "deep learning",
    "flask", "django", "api", "html", "css", "javascript",
    "numpy", "pandas", "scikit-learn", "data analysis", "git"
]

def extract_skills(text):
    text = text.lower()
    return list(set(skill for skill in SKILLS if skill in text))
