import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Services (your Azure Blob + OCR helpers)
from services.blob_service import upload_to_blob
from services.ocr_service import run_ocr

# Load env variables
load_dotenv()

# ------------------------
# Init FastAPI app
# ------------------------
app = FastAPI()

# ------------------------
# CORS Settings
# ------------------------
origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------
# Routes
# ------------------------
@app.get("/")
def root():
    return {"message": "🚀 FastAPI backend running!"}

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    try:
        # Read file
        file_bytes = await file.read()

        # Upload to Azure Blob
        blob_name = upload_to_blob(file_bytes, file.filename)

        # Run OCR
        ocr_result = run_ocr(file_bytes)

        # TODO: Save OCR result to CosmosDB
        return {
            "blob_name": blob_name,
            "ocr_text": ocr_result,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/results")
def results():
    # Placeholder: later connect to Cosmos DB
    return [
        {"id": 1, "filename": "demo.png", "text": "Hello OCR!"}
    ]
class VehicleEntry(BaseModel):
    plate_number: str
    guard_name: str

@app.post("/scan")
async def scan_plate(file: UploadFile = File(...), guard_name: str = Form(...)):
    try:
        # Read uploaded file (image from camera/scanner)
        file_bytes = await file.read()

        # Run OCR to extract plate
        plate_number = run_ocr(file_bytes)

        # Save to DB
        save_vehicle(plate_number, guard_name)

        return {"plate_number": plate_number, "message": "✅ Vehicle stored"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))