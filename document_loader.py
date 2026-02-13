import PyPDF2
import docx

def load_pdf(file_path):

    text = ""

    with open(file_path, "rb") as file:

        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:

            text += page.extract_text() + "\n"

    return text


def load_docx(file_path):

    doc = docx.Document(file_path)

    text = ""

    for para in doc.paragraphs:

        text += para.text + "\n"

    return text


def load_txt(file_path):

    with open(file_path, "r", encoding="utf-8") as file:

        return file.read()


def load_document(file_path):

    if file_path.endswith(".pdf"):
        return load_pdf(file_path)

    elif file_path.endswith(".docx"):
        return load_docx(file_path)

    elif file_path.endswith(".txt"):
        return load_txt(file_path)

    else:
        raise Exception("Unsupported format")

