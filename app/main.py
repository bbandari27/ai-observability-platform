from fastapi import FastAPI, UploadFile
from app.analyzer import analyze_logs

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Observability Platform"}

@app.post("/analyze")
async def analyze(file: UploadFile):
    content = await file.read()
    logs = content.decode("utf-8")

    result = analyze_logs(logs)

    return {"analysis": result}