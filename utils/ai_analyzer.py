def analyze_resume(resume_text, job_description):

    summary = (
        "Resume successfully analyzed.\n"
        "Candidate profile extracted."
    )

    strengths = []
    weaknesses = []
    suggestions = []

    resume = resume_text.lower()

    if "python" in resume:
        strengths.append("Python")

    if "flask" in resume:
        strengths.append("Flask")

    if "sql" in resume:
        strengths.append("SQL")

    if "git" not in resume:
        weaknesses.append("Git not mentioned.")

    if "docker" not in resume:
        weaknesses.append("Docker experience missing.")

    if "aws" not in resume:
        weaknesses.append("Cloud technologies missing.")

    suggestions.append("Add measurable achievements.")
    suggestions.append("Include more technical keywords.")
    suggestions.append("Tailor the resume to the job description.")

    return {
        "summary": summary,
        "strengths": "\n".join(strengths),
        "weaknesses": "\n".join(weaknesses),
        "suggestions": "\n".join(suggestions)
    }