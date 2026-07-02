import pdfplumber
import docx
import re


# ---------------------------------------------------
# Extract text from PDF
# ---------------------------------------------------

def extract_pdf_text(uploaded_file):
    """
    Extract text from PDF.
    """

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# ---------------------------------------------------
# Extract text from DOCX
# ---------------------------------------------------

def extract_docx_text(uploaded_file):
    """
    Extract text from DOCX.
    """

    document = docx.Document(uploaded_file)

    text = "\n".join(
        para.text for para in document.paragraphs
    )

    return text


# ---------------------------------------------------
# Extract text from TXT
# ---------------------------------------------------

def extract_txt_text(uploaded_file):
    """
    Extract text from TXT.
    """

    return uploaded_file.read().decode("utf-8")


# ---------------------------------------------------
# Main Text Extractor
# ---------------------------------------------------

def extract_text(uploaded_file):
    """
    Detect file type automatically.
    """

    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf_text(uploaded_file)

    elif filename.endswith(".docx"):
        return extract_docx_text(uploaded_file)

    elif filename.endswith(".txt"):
        return extract_txt_text(uploaded_file)

    else:
        return ""


# ---------------------------------------------------
# Email Extraction
# ---------------------------------------------------

def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# ---------------------------------------------------
# Phone Extraction
# ---------------------------------------------------

def extract_phone(text):

    pattern = r"(\+?\d[\d\s-]{8,15})"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# ---------------------------------------------------
# Name Extraction
# ---------------------------------------------------

def extract_name(text):
    """
    Uses first non-empty line.
    """

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line.split()) <= 4 and len(line) > 2:

            return line

    return "Not Found"


# ---------------------------------------------------
# Skills Extraction
# ---------------------------------------------------

SKILLS = [

    "Python",
    "SQL",
    "Excel",
    "Tableau",
    "Power BI",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "Java",
    "C++",
    "R",
    "AWS",
    "Azure",
    "GCP",
    "Docker",
    "Kubernetes",
    "Git",
    "Linux",
    "Spark",
    "Hadoop",
    "NLP",
    "Computer Vision",
    "Streamlit",
]

def extract_skills(text):

    found = []

    lower = text.lower()

    for skill in SKILLS:

        if skill.lower() in lower:

            found.append(skill)

    return sorted(list(set(found)))


# ---------------------------------------------------
# Education Extraction
# ---------------------------------------------------

EDUCATION = [

    "B.Tech",
    "M.Tech",
    "B.E",
    "M.E",
    "Bachelor",
    "Master",
    "MBA",
    "BCA",
    "MCA",
    "B.Sc",
    "M.Sc",
    "PhD",
]

def extract_education(text):

    found = []

    lower = text.lower()

    for degree in EDUCATION:

        if degree.lower() in lower:

            found.append(degree)

    return sorted(list(set(found)))


# ---------------------------------------------------
# Experience Extraction
# ---------------------------------------------------

def extract_experience(text):

    pattern = r"(\d+)\+?\s*(?:years|year)"

    matches = re.findall(pattern, text.lower())

    if matches:

        return max(matches) + " Years"

    return "Not Mentioned"


# ---------------------------------------------------
# Resume Parser
# ---------------------------------------------------

def parse_resume(uploaded_file):

    text = extract_text(uploaded_file)

    return {

        "Name": extract_name(text),

        "Email": extract_email(text),

        "Phone": extract_phone(text),

        "Skills": extract_skills(text),

        "Education": extract_education(text),

        "Experience": extract_experience(text),

        "Raw Text": text

    }


# ---------------------------------------------------
# Job Description Parser
# ---------------------------------------------------

def parse_job_description(uploaded_file):

    text = extract_text(uploaded_file)

    return {

        "Skills Required": extract_skills(text),

        "Education Required": extract_education(text),

        "Experience Required": extract_experience(text),

        "Raw Text": text

    }