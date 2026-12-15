# orbit-hub-146 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


**The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources.**

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/framework-FastAPI-02569B.svg)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Description

orbit-hub-146 is an AI/ML developer tool that functions as an agentic social search engine. It researches any topic across 15+ sources including Reddit, X/Twitter, YouTube, TikTok, Hacker News, Polymarket, and more, scoring results by engagement and synthesizing them into briefings via an AI agent judge.

## Features

- **Multi-source research**: Reddit, X, YouTube, TikTok, Hacker News, Polymarket, Instagram, LinkedIn, Dev.to, and 15+ more sources
- **Engagement scoring**: Scores content by upvotes, likes, views, and real-money odds
- **AI agent synthesis**: AI judge synthesizes findings into one brief
- **Plugin-based architecture**: Add your own API keys for authenticated sources
- **Zero config start**: Reddit, HN, Polymarket work immediately without API keys

## Installation

```bash
# Clone and install
git clone <repository-url>
cd orbit-hub-146
pip install -r requirements.txt

# Run the API
uvicorn orbit_hub.app:app --reload

# Access API at http://localhost:8000
```

## Usage

```bash
# Basic API usage
curl http://localhost:8000/
# {"message": "orbit-hub-146 API", "version": "0.1.0"}

curl http://localhost:8000/health
# {"status": "healthy"}
```

## License

MIT License - see the LICENSE file for details.

## Contact

- Website: https://alanvo.net
- X: https://x.com/alanvoasi

Maintainer: Alan Vo <alanvo@gmail.com>
