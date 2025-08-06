import re
from pypdf import PdfReader

def extract_text_from_resume(pdf_file):
    pdf = PdfReader(pdf_file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text() + "\n"
    return text

def extract_sections(text):
    """
    Extracts Summary, Work Experience, Certifications, and Skills sections.
    We look for headers like 'Summary', 'Professional Summary', 'Work Experience', 
    'Certifications', 'Skills', 'Technical Skills'.
    """
    # Normalize text by replacing multiple newlines
    normalized_text = re.sub(r'\n+', '\n', text)

    # Patterns for section headers (case-insensitive)
    sections = {
        "summary": r"(summary|professional summary)",
        "work_experience": r"(work experience|professional experience)",
        "certifications": r"(certifications|certification)",
        "skills": r"(skills|technical skills)"
    }

    # Extract section text
    extracted = {key: "" for key in sections}
    lines = normalized_text.split("\n")
    current_section = None

    for line in lines:
        line_lower = line.strip().lower()
        if any(re.fullmatch(pattern, line_lower) for pattern in sections.values()):
            # Identify the matching section
            for key, pattern in sections.items():
                if re.fullmatch(pattern, line_lower):
                    current_section = key
                    break
        elif current_section and line.strip():
            extracted[current_section] += line + "\n"

    return extracted
