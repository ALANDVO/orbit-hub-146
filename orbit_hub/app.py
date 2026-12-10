"""
orbit-hub-146 - AI/ML developer tools
The #1 agentic social search engine

AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources.
"""
from fastapi import FastAPI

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
