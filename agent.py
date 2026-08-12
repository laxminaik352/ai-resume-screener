from task import calculate_match
from pypdf import PdfReader
import pytesseract
from PIL import Image
import re


# ----------------------------------
# Extract Resume Text
# ----------------------------------

def extract_resume_text(file):

    text = ""

    if file.type == "application/pdf":

        pdf = PdfReader(file)

        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    elif file.type in ["image/png", "image/jpeg", "image/jpg"]:

        image = Image.open(file)

        text = pytesseract.image_to_string(image)

    return text


# ----------------------------------
# Extract Candidate Name
# ----------------------------------

def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if (
            "@" not in line
            and not re.search(r"\d{10}", line)
            and line.lower() not in [
                "resume",
                "curriculum vitae",
                "cv"
            ]
        ):

            words = line.split()

            if 2 <= len(words) <= 4:
                return line

    return "Unknown Candidate"


# ----------------------------------
# Analyze Resume
# ----------------------------------

def analyze_resume(resume, job_description):

    resume_text = extract_resume_text(resume)

    result = calculate_match(
        resume_text,
        job_description
    )

    score = result["score"]

    if score >= 80:
        status = "Strong Match"

    elif score >= 60:
        status = "Moderate Match"

    else:
        status = "Weak Match"

    return {

        "name": extract_name(resume_text),

        "match": score,

        "status": status,

        "matching_skills": result["matched"],

        "missing_skills": result["missing"],

        "verdict": result["verdict"],

        "reason": result["reason"],

        "summary": result["summary"],

        "recommendation": result["recommendation"],

        "strengths": result["strengths"],

        "weaknesses": result["weaknesses"],

        "skill_score": result["skill_score"],

        "experience_score": result["experience_score"],

        "education_score": result["education_score"],

        "project_score": result["project_score"],

        "certification_score": result["certification_score"]

    }