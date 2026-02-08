from fastapi import APIRouter, UploadFile, File
from services.ocr_service import extract_text_from_pdf
from services.llm_service import analyze_insurance

router = APIRouter()


@router.post("/upload-insurance")
async def upload_insurance(file: UploadFile = File(...)):
    content = await file.read()

    text = extract_text_from_pdf(content)

    if not text:
        return {"error": "No text found in document"}

    result = analyze_insurance(text)

    return {
        "extracted_text": text[:500],
        "analysis": result,
    }
