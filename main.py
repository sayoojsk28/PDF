from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
import os

from reportlab.pdfgen import canvas
from docx import Document   # pip install python-docx

app = FastAPI()

UPLOAD_DIR = "uploads"
PDF_DIR = "pdfs"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(PDF_DIR, exist_ok=True)


@app.get("/")
def home():
    return {"The API is Working"}


@app.post("/SentDocx")
async def Sent(file: UploadFile = File(...)):

   
    allowed_types = [
        "text/plain",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only txt or docx allowed"
        )

    
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

   
    base_name = os.path.splitext(file.filename)[0]
    pdf_name = base_name + ".pdf"
    pdf_path = os.path.join(PDF_DIR, pdf_name)

    
    c = canvas.Canvas(pdf_path)

    y = 800

    
    if file.filename.endswith(".txt"):

        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines:
            c.drawString(50, y, line.rstrip())
            y -= 20

            if y < 50:
                c.showPage()
                y = 800

    
    elif file.filename.endswith(".docx"):

        doc = Document(file_path)

        for para in doc.paragraphs:

            text = para.text

            c.drawString(50, y, text)
            y -= 20

            
            y -= 10

            if y < 50:
                c.showPage()
                y = 800

    c.save()

    return FileResponse(
        path=pdf_path,
        filename=pdf_name,
        media_type="application/pdf"
    )

    
    

    
    