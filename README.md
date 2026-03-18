# Trade Opportunities API - Developer Task

A FastAPI service that analyzes Indian market sectors and returns structured trade opportunity reports (Markdown) using Google Gemini AI and real-time web search.

---

## Project Overview

Build a FastAPI service that analyzes market data and provides trade opportunity insights for specific sectors in India.

### Core requirement

Create one main endpoint that accepts a sector name (for example `"pharmaceuticals"`, `"technology"`, `"agriculture"`) and returns a structured market analysis report with current trade opportunities **as a Markdown document** (so it can be saved as a `.md` file).

### What this project implements (mapped to requirements)

- **Backend framework (FastAPI)**: Async FastAPI app with automatic OpenAPI docs.
- **Session management**: Signed cookie-based sessions (no database).
- **Rate limiting**: SlowAPI is applied on `GET /analyze/{sector}`; rate limiting is keyed by **session** (falls back to IP).
- **Security best practices**:
  - API key authentication via `X-API-Key`
  - Session cookies are signed
  - Clear error responses for external service failures
- **Input validation**: `sector` is normalized and validated against a supported sector allow-list.
- **AI / data sources**:
  - **LLM**: Google Gemini API generates the analysis
  - **Web search**: DuckDuckGo Search gathers recent market/news snippets used as context
- **Storage**: In-memory only (session usage counters, rate limiting)

### Core workflow

1. Accept a sector name as input
2. Search for current market data/news for that sector
3. Use the Gemini API to analyze the collected information
4. Generate a structured Markdown report
5. Apply rate limiting + authentication to prevent abuse

---

## Tech Stack

- **Framework:** FastAPI (Python)
- **AI Model:** Google Gemini 2.5 Flash
- **Web Search:** DuckDuckGo Search
- **Rate Limiting:** SlowAPI
- **Authentication:** API Key (Header-based)

---


## API USAGE

- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc documentation:** `http://127.0.0.1:8000/redoc`

### Authentication
All requests require an API key passed as a header:
```
X-API-Key: tradeapi2026
```
---

## Project Structure
```
trade-opportunities-api/
│
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── README.md
│
└── app/
    ├── core/
    │   ├── config.py       # Environment config
    │   ├── auth.py         # API Key authentication
    │   └── rate_limiter.py # Rate limiting setup
    │
    ├── routes/
    │   └── analyze.py      # GET /analyze/{sector}
    │
    ├── services/
    │   ├── search.py       # DuckDuckGo web search
    │   └── gemini.py       # Gemini AI analysis
    │
    └── models/
        └── schemas.py      # Response schemas
```




### Endpoint

#### GET /analyze/{sector}
Returns a detailed markdown trade analysis report for the given sector.

**Supported sectors:**
- `"pharmaceuticals"`
- `"technology"`
- `"agriculture"`
- `"textiles"`
- `"automobile"`
- `"chemicals"`
- `"electronics"`
- `"food"`
- `"energy"`
- `"steel"`
- `"cement"`
- `"banking"`
- `"retail"`
- `"healthcare"`
- `"education"`

**Example Request:**
```bash
curl -X GET "http://localhost:8000/analyze/pharmaceuticals" \
  -H "X-API-Key: tradeapi2026"
```

**Example Response:**
```markdown
# Pharmaceuticals Sector - India Trade Opportunities Report

## 1. Executive Summary
...

## 2. Current Market Overview
...
```

---

## Rate Limiting
- **5 requests per minute** per session (falls back to IP if session is missing)
- Exceeding the limit returns HTTP 429

---

## Setup

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Create `.env` (example):

```env
GEMINI_API_KEY=your_gemini_api_key_here
API_KEY=tradeapi2026
SECRET_KEY=change-me-to-a-long-random-string
```

3. Run the server:

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## Error Codes

| Code | Meaning |
|------|---------|
| 401  | Invalid or missing API key |
| 400  | Invalid sector name |
| 429  | Rate limit exceeded |
| 500  | Internal server error (AI/Search failure) |

---

## Sample Sectors to Test
```bash
GET /analyze/pharmaceuticals
GET /analyze/technology
GET /analyze/agriculture
GET /analyze/textiles
```

---

## Conclusion

This API provides sector-wise trade opportunity reports for India as structured Markdown output.
It includes session-based rate limiting, API-key authentication, and robust input validation for safe usage.