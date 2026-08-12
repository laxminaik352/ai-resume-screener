import re


# -----------------------------
# Skill Database
# -----------------------------

SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "C#",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Angular",
    "Node.js",
    "Express",
    "Flask",
    "Django",
    "SQL",
    "MySQL",
    "MongoDB",
    "Oracle",
    "Git",
    "GitHub",
    "Docker",
    "Kubernetes",
    "AWS",
    "Azure",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "NumPy",
    "Pandas",
    "OpenCV",
    "NLP",
    "Power BI",
    "Excel",
    "Data Structures",
    "Algorithms",
    "Communication",
    "Leadership",
    "Problem Solving"
]


# -----------------------------
# Find Skills
# -----------------------------

def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS:

        if skill.lower() in text:
            found.append(skill)

    return sorted(list(set(found)))


# -----------------------------
# Experience Detection
# -----------------------------

def extract_experience(text):

    text = text.lower()

    pattern = r"(\d+)\+?\s*(year|years)"

    match = re.search(pattern, text)

    if match:
        return int(match.group(1))

    return 0


# -----------------------------
# Education
# -----------------------------

def education_score(resume):

    resume = resume.lower()

    education = [
        "bca",
        "b.tech",
        "be",
        "mca",
        "m.tech",
        "bsc",
        "msc"
    ]

    for degree in education:
        if degree in resume:
            return 100

    return 50


# -----------------------------
# Certifications
# -----------------------------

def certification_score(resume):

    resume = resume.lower()

    keywords = [
        "certificate",
        "certification",
        "coursera",
        "udemy",
        "google",
        "aws",
        "microsoft"
    ]

    for word in keywords:
        if word in resume:
            return 100

    return 40


# -----------------------------
# Projects
# -----------------------------

def project_score(resume):

    resume = resume.lower()

    words = [
        "project",
        "developed",
        "built",
        "implemented",
        "application"
    ]

    count = 0

    for word in words:

        if word in resume:
            count += 1

    return min(count * 25, 100)


# -----------------------------
# Main ATS Engine
# -----------------------------

def calculate_match(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(job_description)

    matched = []

    missing = []

    for skill in jd_skills:

        if skill in resume_skills:
            matched.append(skill)

        else:
            missing.append(skill)

    # --------------------------
    # Skill Score
    # --------------------------

    if len(jd_skills) == 0:
        skill_score = 0
    else:
        skill_score = round(
            len(matched) / len(jd_skills) * 100
        )

    # --------------------------
    # Experience Score
    # --------------------------

    resume_exp = extract_experience(resume_text)

    jd_exp = extract_experience(job_description)

    if jd_exp == 0:

        experience_score = 100

    elif resume_exp >= jd_exp:

        experience_score = 100

    else:

        experience_score = round(
            resume_exp / jd_exp * 100
        )

    # --------------------------
    # Other Scores
    # --------------------------

    edu_score = education_score(resume_text)

    cert_score = certification_score(resume_text)

    proj_score = project_score(resume_text)

    # --------------------------
    # Final Weighted Score
    # --------------------------

    final_score = round(

        skill_score * 0.50 +

        experience_score * 0.20 +

        edu_score * 0.10 +

        cert_score * 0.10 +

        proj_score * 0.10

    )

    # --------------------------
    # Verdict
    # --------------------------

    if final_score >= 80:

        verdict = "Strong Match"

        reason = (
            "The resume closely matches the job requirements with strong technical skills, relevant experience, education, and projects."
        )

        recommendation = "Highly Recommended"

    elif final_score >= 60:

        verdict = "Moderate Match"

        reason = (
            "The resume satisfies many requirements but has some missing skills or limited experience."
        )

        recommendation = "Recommended with Improvements"

    else:

        verdict = "Weak Match"

        reason = (
            "The resume is missing several important requirements mentioned in the job description."
        )

        recommendation = "Not Recommended"

    strengths = []

    if len(matched):
        strengths.append("Strong technical skill match")

    if proj_score >= 75:
        strengths.append("Good project experience")

    if cert_score == 100:
        strengths.append("Relevant certifications")

    if experience_score == 100:
        strengths.append("Required experience available")

    weaknesses = []

    if len(missing):
        weaknesses.append(
            "Missing skills: " + ", ".join(missing)
        )

    if cert_score < 100:
        weaknesses.append("No certifications found")

    if proj_score < 50:
        weaknesses.append("Limited project experience")

    summary = (
        f"The resume matches approximately {final_score}% "
        f"of the job requirements."
    )

    return {

        "score": final_score,

        "matched": matched,

        "missing": missing,

        "skill_score": skill_score,

        "experience_score": experience_score,

        "education_score": edu_score,

        "project_score": proj_score,

        "certification_score": cert_score,

        "verdict": verdict,

        "reason": reason,

        "recommendation": recommendation,

        "strengths": strengths,

        "weaknesses": weaknesses,

        "summary": summary

    }