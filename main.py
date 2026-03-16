import os
import logging
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# --- Config ---
LISTEN_DIR = r"C:\KFPrintListen\ListeningDirectory"
API_KEY = "AC/DC1979ortegalab"

# --- Logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("kf-print-api.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# --- App ---
app = FastAPI(title="KF Print Listener API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

# --- Schema ---
class PrintJob(BaseModel):
    content: str
    filename: str = "printjob.txt"
    api_key: str

# --- Routes ---
@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/write-file")
def write_file(job: PrintJob):
    # Validate API key
    if job.api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    # Sanitize filename — no path traversal attacks
    filename = os.path.basename(job.filename)
    if not filename.endswith(".txt"):
        filename += ".txt"

    try:
        os.makedirs(LISTEN_DIR, exist_ok=True)
        full_path = os.path.join(LISTEN_DIR, filename)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(job.content)
        logger.info(f"File written: {full_path}")
        return {"success": True, "path": full_path}

    except Exception as e:
        logger.error(f"Write failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))