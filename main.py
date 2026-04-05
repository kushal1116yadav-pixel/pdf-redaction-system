from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import shutil

from pdf_redactor import redact_pdf

app = FastAPI()

INPUT_FILE = "input.pdf"
OUTPUT_FILE = "redacted_output.pdf"


@app.get("/")
def home():
    return {"message": "PDF Redaction API is running"}


@app.post("/redact-pdf")
async def redact_pdf_api(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Please upload a PDF file only."}

    with open(INPUT_FILE, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    redact_pdf(INPUT_FILE, OUTPUT_FILE)

    return FileResponse(
        OUTPUT_FILE,
        media_type="application/pdf",
        filename="redacted_output.pdf"
    )