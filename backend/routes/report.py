
import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from pypdf import PdfReader
from PIL import Image, ImageOps, UnidentifiedImageError
from io import BytesIO
import pytesseract

from report_analyzer import analyze_report


# -----------------------------------------
# TESSERACT CONFIGURATION
# -----------------------------------------

_tesseract_cmd = os.getenv("TESSERACT_CMD", "").strip()
if _tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = _tesseract_cmd
elif os.name == "nt" and os.path.exists(r"C:\Program Files\Tesseract-OCR\tesseract.exe"):
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

OCR_LANGUAGES = "eng+hin+tel"
MAX_FILE_SIZE = 10 * 1024 * 1024


router = APIRouter(
    prefix="/api/report",
    tags=["Medical Report Analyzer"]
)


class ReportRequest(BaseModel):
    report_text: str


# -----------------------------------------
# TEXT ANALYSIS
# -----------------------------------------

@router.post("/analyze")
def analyze_medical_report(request: ReportRequest):

    if not request.report_text.strip():
        return {
            "success": False,
            "message": "Please enter medical report text."
        }

    try:
        findings = analyze_report(request.report_text)

        return {
            "success": True,
            "source": "text",
            "findings": findings
        }

    except Exception:
        return {
            "success": False,
            "message": "Unable to analyze the medical report."
        }


# -----------------------------------------
# PDF UPLOAD AND ANALYSIS
# -----------------------------------------

@router.post("/upload-pdf")
async def upload_medical_report(
    file: UploadFile = File(...)
):

    try:
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Please upload a valid PDF file."
            )

        pdf_bytes = await file.read()

        if len(pdf_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="PDF file must be smaller than 10 MB."
            )

        if not pdf_bytes.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="The uploaded file is not a valid PDF."
            )

        pdf_reader = PdfReader(BytesIO(pdf_bytes))

        if pdf_reader.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Password-protected PDFs are not supported."
            )

        extracted_text = ""

        for page in pdf_reader.pages:
            extracted_text += (page.extract_text() or "") + "\n"

        extracted_text = extracted_text.strip()

        if not extracted_text:
            return {
                "success": False,
                "message": (
                    "No readable text found. This may be a scanned PDF. "
                    "Image-based PDF OCR is not yet supported."
                )
            }

        findings = analyze_report(extracted_text)

        return {
            "success": True,
            "source": "pdf",
            "filename": file.filename,
            "total_pages": len(pdf_reader.pages),
            "extracted_text": extracted_text,
            "findings": findings
        }

    except HTTPException:
        raise

    except Exception:
        return {
            "success": False,
            "message": "Unable to process this PDF."
        }

    finally:
        await file.close()


# -----------------------------------------
# IMAGE UPLOAD AND OCR ANALYSIS
# -----------------------------------------

@router.post("/upload-image")
async def upload_medical_image(
    file: UploadFile = File(...)
):

    try:
        if not file.filename:
            raise HTTPException(
                status_code=400,
                detail="Please select an image."
            )

        allowed_extensions = (
            ".jpg", ".jpeg", ".png", ".webp"
        )

        if not file.filename.lower().endswith(allowed_extensions):
            raise HTTPException(
                status_code=400,
                detail="Only JPG, JPEG, PNG and WEBP images are supported."
            )

        image_bytes = await file.read()

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="The uploaded image is empty."
            )

        if len(image_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="Image must be smaller than 10 MB."
            )

        # Open and validate the image
        try:
            with Image.open(BytesIO(image_bytes)) as uploaded_image:

                if uploaded_image.format not in (
                    "JPEG", "PNG", "WEBP"
                ):
                    raise HTTPException(
                        status_code=400,
                        detail="Unsupported image format."
                    )

                uploaded_image.load()

                # Correct image orientation
                processed_image = ImageOps.exif_transpose(
                    uploaded_image
                ).convert("RGB")

        except UnidentifiedImageError:
            raise HTTPException(
                status_code=400,
                detail="The uploaded file is not a valid image."
            )

        # Extract text using English, Hindi and Telugu OCR
        extracted_text = pytesseract.image_to_string(
            processed_image,
            lang=OCR_LANGUAGES,
            config="--psm 6"
        ).strip()

        if not extracted_text:
            return {
                "success": False,
                "source": "image",
                "message": (
                    "No readable report text was detected. "
                    "Please upload a clearer image of a written report. "
                    "MRI, CT and X-ray visual interpretation is not "
                    "supported by this OCR feature."
                )
            }

        # Reuse existing medical report analyzer
        findings = analyze_report(extracted_text)

        return {
            "success": True,
            "source": "image",
            "filename": file.filename,
            "extracted_text": extracted_text,
            "findings": findings
        }

    except HTTPException:
        raise

    except pytesseract.TesseractNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Tesseract OCR was not found."
        )

    except pytesseract.TesseractError:
        raise HTTPException(
            status_code=500,
            detail="OCR processing failed. Please check OCR language files."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process this image."
        )

    finally:
        await file.close()
