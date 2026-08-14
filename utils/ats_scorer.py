import re


def calculate_ats_score(resume_text, job_description):
    """
    Calculate ATS score (0-100) based on matching keywords.
    """

    if not job_description.strip():
        return 50

    resume_words = set(
        re.findall(r"\w+", resume_text.lower())
    )

    jd_words = set(
        re.findall(r"\w+", job_description.lower())
    )

    if len(jd_words) == 0:
        return 0

    common = resume_words.intersection(jd_words)

    score = int(
        (len(common) / len(jd_words)) * 100
    )

    return min(score, 100)