"""
orbit-hub-146 - AI/ML developer tools
The #1 agentic social search engine

AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources.
"""
from fastapi import FastAPI
import os
import sys

app = FastAPI(
    title="orbit-hub-146",
    description="AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {"message": "orbit-hub-146 API", "version": "0.1.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/status")
async def status():
    """Runtime status endpoint for developer tools."""
    return {
        "version": "0.1.0",
        "environment": os.environ.get("ORBIT_ENV", "development"),
        "python_version": sys.version.split(" ")[0],
        "workdir": os.getcwd(),
    }
