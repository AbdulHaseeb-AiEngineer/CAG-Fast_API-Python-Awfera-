# CAG FastAPI – Chat With Your PDF

FastAPI app: upload PDFs, extract text (pypdf), answer questions with Google Gemini. Includes a single-file web UI.

## How it works (CAG = Context-Augmented Generation)
No vector DB or chunking: the whole PDF text is sent to Gemini as context with every question.
1. **Upload** – browser generates a UUID and calls `POST /upload/{uuid}?username=…`. Server validates (PDF, ≤10 MB, non-empty), saves a temp file, extracts text with pypdf, deletes the file, and stores `{username, content, created_at, file_count}` in `data_store[uuid]`.
2. **Append** – `PUT /update/{uuid}` extracts a new PDF and appends its text to the same document.
3. **Ask** – `GET /query/{uuid}?query=…&username=…` checks the UUID (404) and owner (403), then `llm_client` sends the stored text (as system-instruction context) plus the question to Gemini, streams the reply, and returns it as `llm_response`. Gemini failures return 502 with the reason.
4. **Manage** – `DELETE /data/{uuid}` removes a document; `GET /list_uuids` feeds the UI's document list.

## What's in it
- **Backend**: FastAPI router + small utils (PDF extraction, Gemini client, file/console logger).
- **Storage**: a plain in-memory dict (no database, no auth beyond the optional username check).
- **UI**: one static page – drag-and-drop upload, document list, chat with markdown-style answers; remembers username and file names in `localStorage`.
- **Config/ops**: `.env` for secrets, daily log files, auto-generated Swagger docs.

## Layout
- `requirements.txt` – at repo root; app code lives in `python_project/`
- `python_project/main.py` – app entry; `/` serves `static/index.html`, API under `/api/v1`
- `python_project/src/routers/data_handler.py` – endpoints (upload, update, query, delete, list_uuids)
- `python_project/src/utils/` – `llm_client.py` (Gemini), `pdf_processor.py`, `logger.py`
- `python_project/src/data_store.py` – in-memory dict (data is lost on restart/reload)
- `python_project/static/index.html` – chat UI (vanilla HTML/CSS/JS, no build step)

## Run
Run from `python_project/` (conda env `rag_all`):
```
pip install -r ../requirements.txt
uvicorn main:app --port 8001
```
UI: http://127.0.0.1:8001/ · Swagger: `/docs`

## Config
`python_project/.env` (git-ignored; copy from `.env.example`):
- `GEMINI_API_KEY` (required)
- `GEMINI_MODEL` (optional, default `gemini-3.5-flash-lite`)

## Notes
- Never commit `.env` or put a real key in `.env.example`.
- Gemini model names get retired; a 404 from Google means pick a model from `client.models.list()`.
- `--reload` restarts the server on code edits and clears stored documents.
- Upload limit 10 MB, PDF only; logs go to `python_project/logs/`.
- No tests in the repo.
