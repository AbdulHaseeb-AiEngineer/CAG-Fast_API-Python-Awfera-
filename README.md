
# CAG Project - Chat With Your PDF 📄🤖

# Awfera Final Project Python Programming Course 

An AI-powered REST API that enables intelligent question-answering over PDF documents using Google's Gemini AI model.

## 🌟 Features

- **PDF Upload & Processing**: Extract text from PDF documents automatically
- **AI-Powered Q&A**: Ask questions about your documents using Google Gemini
- **User Management**: Associate documents with usernames for multi-user support
- **UUID-Based Storage**: Manage multiple documents independently
- **RESTful API**: Clean, well-documented endpoints with automatic Swagger UI
- **Comprehensive Validation**: File type, size, and content validation
- **Error Handling**: Proper HTTP status codes and descriptive error messages
- **Logging System**: Track all operations for debugging and monitoring## 📂 Project Structure

```
cag-fastapi/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
└── python_project/              # Application (run commands from here)
    ├── main.py                  # Application entry point
    ├── .env                     # Your API key (create from .env.example, git-ignored)
    ├── .env.example             # Environment variables template
    ├── .gitignore
    ├── static/
    │   └── index.html           # Chat web UI (served at "/")
    ├── logs/                    # Application logs (auto-generated)
    │   └── app_YYYYMMDD.log
    └── src/
        ├── data_store.py        # In-memory data storage
        ├── routers/
        │   └── data_handler.py  # API endpoints
        └── utils/
            ├── pdf_processor.py # PDF text extraction
            ├── llm_client.py    # Gemini AI integration
            └── logger.py        # Logging configuration
```
```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │ HTTP Requests
       ▼
┌─────────────────────┐
│   FastAPI Server    │
│  ┌───────────────┐  │
│  │ Data Handler  │  │
│  │  (Routers)    │  │
│  └───────┬───────┘  │
│          │          │
│  ┌───────▼───────┐  │
│  │  PDF Parser   │  │
│  │   (PyPDF)     │  │
│  └───────────────┘  │
└──────────┬──────────┘
           │
           ▼
    ┌──────────────┐
    │ Google Gemini│
    │      AI      │
    └──────────────┘
```         

## Tech Stack

- **[FastAPI](https://fastapi.tiangolo.com/)**: Modern, fast web framework for building APIs
- **[PyPDF](https://pypdf.readthedocs.io/)**: PDF text extraction library
- **[Google Gemini AI](https://ai.google.dev/)**: Large language model for question answering
- **[Uvicorn](https://www.uvicorn.org/)**: ASGI server for running the application
- **[Python 3.11](https://www.python.org/)**: Programming language with type hints




### Logging

Logs are automatically created in the `logs/` directory with daily rotation:
- Location: `logs/app_YYYYMMDD.log`
- Format: `timestamp - module - level - message`
- Outputs: File and console
## Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

2. **Create and activate a virtual environment**
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```
(A conda environment works too: `conda activate <env-name>`.)

3. **Install the dependencies** (from the repository root)
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
Inside `python_project/`, copy the template and add your key:
```bash
cd python_project
copy .env.example .env     # Windows  (Linux/Mac: cp .env.example .env)
```
Then edit `.env`:
```
GEMINI_API_KEY=your_api_key_here
```
Get a key at https://aistudio.google.com/apikey

5. **Run the application** (from `python_project/`)
```bash
uvicorn main:app --reload --port 8001
```

6. **Open it**
- Chat UI: http://127.0.0.1:8001/
- Swagger API docs: http://127.0.0.1:8001/docs

## Using the web UI

1. Enter a username (3+ characters).
2. Choose a PDF and click **Upload new**.
3. Select the document in the list, type a question and press **Ask**.
4. Use **Add to selected** to append another PDF to a document, or **Delete** to remove it.

Documents are stored in memory, so they are lost when the server restarts.

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GEMINI_API_KEY` | Yes | Google Gemini API key used to answer questions |
| `GEMINI_MODEL` | No | Gemini model name (default: `gemini-3.5-flash-lite`) |

## Endpoints Overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Chat web UI |
| `POST` | `/api/v1/upload/{uuid}` | Upload a new PDF document |
| `PUT` | `/api/v1/update/{uuid}` | Append content to existing document |
| `GET` | `/api/v1/query/{uuid}` | Ask questions about the document |
| `DELETE` | `/api/v1/data/{uuid}` | Delete document data |
| `GET` | `/api/v1/list_uuids` | List all stored documents |


##  Security Considerations & Limitations
## API Key: 
Keep your GEMINI_API_KEY secure and never commit it to version control
## File Size Limit:
Maximum upload size is 10MB
## File Type Validation: 
Only PDF files are accepted

## 
 📊 API Response Codes


| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created (upload successful) |
| 400 | Bad Request (invalid file type, empty file) |
| 403 | Forbidden (access denied) |
| 404 | Not Found (UUID doesn't exist) |
| 413 | Payload Too Large (file exceeds 10MB) |
| 422 | Unprocessable Entity (PDF has no extractable text) |
| 500 | Internal Server Error 
