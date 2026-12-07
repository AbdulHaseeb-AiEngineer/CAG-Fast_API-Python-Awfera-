from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from src.routers import data_handler

STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(
    title="CAG Project API Chat With Your PDF",
    description="API for uploading PDFs, querying content via LLM, and managing data.",
    version="0.0.1",
)

app.include_router(
    data_handler.router,
    prefix="/api/v1",
    tags=["Data Handling And Chat with PDF"],
)


@app.get("/", include_in_schema=False)
def read_root():
    """
    Serves the chat web UI (static/index.html). Swagger docs remain at /docs.
    """
    return FileResponse(STATIC_DIR / "index.html")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app, host="127.0.0.1", port=8001
    )
