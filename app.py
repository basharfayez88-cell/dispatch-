import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI(title="Service API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>Service Live</title>
      </head>
      <body style="font-family: system-ui, sans-serif; max-width: 720px; margin: 4rem auto; padding: 0 1rem;">
        <h1>Service is running</h1>
        <p>FastAPI deployment on Render is active.</p>
        <p>Check <a href="/health">/health</a> for status.</p>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return JSONResponse({"status": "ok", "service": "running"})


@app.get("/api/info")
def info():
    return {
        "status": "ok",
        "environment": os.getenv("RENDER_INSTANCE_ID", "local"),
    }
