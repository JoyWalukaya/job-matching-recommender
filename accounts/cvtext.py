from pypdf import PdfReader
import docx

#reading the text out of an uploaded cv file,pdf or word
def extract_cv_text(cv_field):
    path=cv_field.path
    lower=path.lower()
    try:
        if lower.endswith(".pdf"):
            reader=PdfReader(path)
            #joining the text of every page
            return "\n".join(page.extract_text() for page in reader.pages)
        if lower.endswith(".docx"):
            document = docx.Document(path)
            #joining the text of every paragraph
            return "\n".join(p.text for p in document.paragraphs)
    except Exception:
        return ""
    return ""    