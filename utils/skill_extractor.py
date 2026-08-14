import re

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "html",
    "css",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "flask",
    "django",
    "fastapi",
    "react",
    "angular",
    "vue",
    "node.js",
    "express",
    "spring",
    "docker",
    "kubernetes",
    "git",
    "github",
    "aws",
    "azure",
    "tensorflow",
    "pytorch",
    "machine learning",
    "deep learning",
    "opencv",
    "pandas",
    "numpy",
    "scikit-learn"
]


def extract_skills(text):
    text = text.lower()

    found = []

    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.append(skill)

    return sorted(list(set(found)))