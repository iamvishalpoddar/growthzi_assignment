import PyPDF2
import docx

def parse_resume(file):
    text = ""

    if file.filename.endswith('.pdf'):
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() + " "
    elif file.filename.endswith('.docx'):
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + " "
    else:
        return {"error": "Unsupported file type"}

    # Very basic keyword-based parsing
    return {
        "hero": {"name": text.split()[0], "bio": "Aspiring developer"},
        "about": {"summary": text[:200]},
        "skills": ["Python", "Flask", "MongoDB"],
        "experience": ["Software Intern at XYZ"],
        "education": ["B.Tech in CSE"],
        "contact": {"email": "example@email.com"}
    }
