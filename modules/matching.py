from collections import Counter


# ---------------------------------------------------
# Skill Match Percentage
# ---------------------------------------------------

def calculate_match(resume_data, jd_data):
    """
    Calculate Resume vs JD Match Percentage
    """

    resume_skills = set(
        skill.lower()
        for skill in resume_data.get("Skills", [])
    )

    jd_skills = set(
        skill.lower()
        for skill in jd_data.get("Skills Required", [])
    )

    if len(jd_skills) == 0:
        return 0

    matched = resume_skills.intersection(jd_skills)

    score = (len(matched) / len(jd_skills)) * 100

    return round(score, 2)


# ---------------------------------------------------
# Matching Skills
# ---------------------------------------------------

def matching_skills(resume_data, jd_data):

    resume_skills = set(
        skill.lower()
        for skill in resume_data.get("Skills", [])
    )

    jd_skills = set(
        skill.lower()
        for skill in jd_data.get("Skills Required", [])
    )

    return sorted(list(resume_skills.intersection(jd_skills)))


# ---------------------------------------------------
# Missing Skills
# ---------------------------------------------------

def missing_skills(resume_data, jd_data):

    resume_skills = set(
        skill.lower()
        for skill in resume_data.get("Skills", [])
    )

    jd_skills = set(
        skill.lower()
        for skill in jd_data.get("Skills Required", [])
    )

    return sorted(list(jd_skills - resume_skills))


# ---------------------------------------------------
# Extra Skills
# ---------------------------------------------------

def extra_skills(resume_data, jd_data):

    resume_skills = set(
        skill.lower()
        for skill in resume_data.get("Skills", [])
    )

    jd_skills = set(
        skill.lower()
        for skill in jd_data.get("Skills Required", [])
    )

    return sorted(list(resume_skills - jd_skills))


# ---------------------------------------------------
# Recommendation
# ---------------------------------------------------

def recommendation(score):

    if score >= 85:
        return "Highly Recommended"

    elif score >= 70:
        return "Recommended"

    elif score >= 50:
        return "Consider"

    else:
        return "Not Recommended"


# ---------------------------------------------------
# Candidate Strength
# ---------------------------------------------------

def candidate_strength(resume_data):

    skills = resume_data.get("Skills", [])

    education = resume_data.get("Education", [])

    experience = resume_data.get(
        "Experience",
        "0 Years"
    )

    strengths = []

    if len(skills) >= 8:
        strengths.append("Strong Technical Skill Set")

    elif len(skills) >= 5:
        strengths.append("Good Technical Skills")

    if len(education) > 0:
        strengths.append("Educational Qualification Available")

    if "5" in experience or "6" in experience \
        or "7" in experience or "8" in experience \
        or "9" in experience:
        strengths.append("Experienced Candidate")

    if len(strengths) == 0:
        strengths.append("Fresher / Limited Information")

    return strengths


# ---------------------------------------------------
# Complete Matching Report
# ---------------------------------------------------

def generate_report(resume_data, jd_data):

    score = calculate_match(
        resume_data,
        jd_data
    )

    return {

        "Match Percentage": score,

        "Matching Skills":
            matching_skills(
                resume_data,
                jd_data
            ),

        "Missing Skills":
            missing_skills(
                resume_data,
                jd_data
            ),

        "Extra Skills":
            extra_skills(
                resume_data,
                jd_data
            ),

        "Recommendation":
            recommendation(score),

        "Strengths":
            candidate_strength(
                resume_data
            )

    }