from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
import os
from generator import create_visual

app = FastAPI()

# Allow the HTML file to communicate with the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure output directory exists
os.makedirs("output", exist_ok=True)

class RequestData(BaseModel):
    prompt: str
    top_text: str = ""
    bottom_text: str = ""

@app.post("/generate")
async def generate_meme(data: RequestData):
    try:
        filename = f"output/{uuid.uuid4()}.png"
        img = create_visual(data.prompt, data.top_text, data.bottom_text)
        img.save(filename)
        # Return the filename so the frontend knows what to look for
        return {"status": "success", "filename": os.path.basename(filename)}
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{filename}")
async def get_image(filename: str):
    return FileResponse(f"output/{filename}")