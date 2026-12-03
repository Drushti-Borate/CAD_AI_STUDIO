from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

from gemini_service import generate_code, refine_code
from freecad_executor import execute_freecad
from error_refiner import handle_generation

app = FastAPI(title="CAD AI Studio")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PromptRequest(BaseModel):
    prompt: str

class RetryRequest(BaseModel):
    prompt: str
    error: str
    code: str

@app.post("/generate")
async def generate(request: PromptRequest):
    try:
        result = await handle_generation(request.prompt)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/retry")
async def retry(request: RetryRequest):
    try:
        # In a real app this would go through the refiner, but for direct retry:
        refined_code = await refine_code(request.prompt, request.error, request.code)
        exec_result = execute_freecad(refined_code)
        if not exec_result["success"]:
            return JSONResponse(status_code=400, content=exec_result)
        return exec_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{file}")
async def download(file: str):
    file_path = os.path.join("backend", "generated", file)
    if os.path.exists(file_path):
        return FileResponse(file_path, filename=file)
    raise HTTPException(status_code=404, detail="File not found")

@app.get("/logs")
async def logs():
    log_file = os.path.join("backend", "logs", "app.log")
    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            return {"logs": f.read()}
    return {"logs": ""}
