# backend/aggregator/app.py
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
import requests
import json
import time
import asyncio

app = FastAPI(title="Aggregator Service")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SERVICES = {
    "fraud": "http://127.0.0.1:8001/alerts",
    "churn": "http://127.0.0.1:8002/alerts",
    "maintenance": "http://127.0.0.1:8003/alerts",
}

def fetch_one(url):
    try:
        r = requests.get(url, timeout=2)
        if r.status_code == 200:
            return r.json()
    except Exception:
        return []

@app.get("/dashboard/alerts")
def dashboard_alerts():
    # fetch from each service, combine
    data = {}
    for k, url in SERVICES.items():
        data[k] = fetch_one(url)
    return JSONResponse(content=data)

@app.get("/dashboard/stream")
def stream():
    async def event_generator():
        while True:
            data = {}
            for k, url in SERVICES.items():
                data[k] = fetch_one(url)
            payload = json.dumps(data)
            yield f"data: {payload}\n\n"
            await asyncio.sleep(4)
    return StreamingResponse(event_generator(), media_type="text/event-stream")