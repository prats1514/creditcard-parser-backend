from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os
from utils.extract_text import extract_text_from_pdf
from parsers import icici_parser, axis_parser, hdfc_parser, idfcfirst_parser, syndicate_parser

app = FastAPI(title="Credit Card Statement Parser")

# CORS (to allow React frontend to access backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def root():
    return {"message": "Credit Card Parser API running successfully!"}

@app.post("/upload/")
async def upload_statement(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Step 1: Extract raw text
    raw_text = extract_text_from_pdf(file_path)

    # Step 2: Detect bank type (simple keyword-based)
    bank = "unknown"
    if "ICICI" in raw_text:
        bank = "icici"
    elif "HDFC" in raw_text:
        bank = "hdfc"
    elif "AXIS" in raw_text or "Flipkart" in raw_text:
        bank = "axis"
    elif "IDFC" in raw_text:
        bank = "idfcfirst"
    elif "Syndicate" in raw_text or "VISA" in raw_text:
        bank = "syndicate"

    # Step 3: Extract key info (call respective parser)
    if bank == "icici":
        data = icici_parser.parse_icici(raw_text)
    elif bank == "hdfc":
        data = hdfc_parser.parse_hdfc(raw_text)
    elif bank == "axis":
        data = axis_parser.parse_axis(raw_text)
    elif bank == "idfcfirst":
        data = idfcfirst_parser.parse_idfcfirst(raw_text)
    elif bank == "syndicate":
        data = syndicate_parser.parse_syndicate(raw_text)
    else:
        data = {"error": "Bank not recognized"}

    return {"bank": bank, "data": data}
