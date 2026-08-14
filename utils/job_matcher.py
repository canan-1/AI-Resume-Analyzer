from utils.skill_extractor import extract_skills


def match_resume_with_job(resume_text, job_description):

    resume_skills = set(
        extract_skills(resume_text)
    )

    job_skills = set(
        extract_skills(job_description)
    )

    matched = sorted(
        resume_skills.intersection(job_skills)
    )

    missing = sorted(
        job_skills - resume_skills
    )

    return {
        "matched": matched,
        "missing": missing
    }