import os, shutil
from pathlib import Path
from fastapi import FastAPI, File, Form, Response, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_page():
    return HTMLResponse(content=Path("index.html").read_text(encoding="utf-8"))

@app.get("/favicon.ico")
async def favicon():
    return Response(status_code=204)

@app.post("/upload")
async def handle_upload(name: str = Form(...), upload: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, upload.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload.file, buffer)
    return {"status": "success", "submitted_name": name, "saved_filename": upload.filename,
            "content_type": upload.content_type, "saved_to": os.path.abspath(file_path)}
