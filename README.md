# KF Print Listener API

A simple FastAPI application designed to receive print job payloads securely and write them as text files to a specific local directory (`C:\KFPrintListen\ListeningDirectory`).

## Prerequisites

- **Python 3.13** or newer
- **Git**
- **uv** (Python package and project manager)
  - Install via PowerShell (Windows): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
  - Or see [uv installation docs](https://docs.astral.sh/uv/getting-started/installation/)

## Getting Started

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd kf-print-api
   ```

2. **Install dependencies**
   This project uses `uv` to manage dependencies. Run the following command to create a virtual environment and sync the exact dependencies from `uv.lock`.
   ```bash
   uv sync
   ```

3. **Configure the Environment**
   Important configuration variables are currently defined at the top of `main.py`:
   - `LISTEN_DIR`: The directory where print files will be saved. Default is `C:\KFPrintListen\ListeningDirectory`. **Ensure this directory exists and is writable**, or change it to match your system.
   - `API_KEY`: The secret key required to write a file. Ensure you pass exactly this key in the `api_key` field of your request payload.

4. **Run the Server**
   Use `uv` to natively run the application with Uvicorn inside the isolated environment:
   ```bash
   uv run uvicorn main:app --reload
   ```

   The API will start at `http://127.0.0.1:8000`.

## API Endpoints

### `GET /health`
Returns the health status of the API.
- **Method**: `GET`
- **Response**: `{"status": "ok"}`

### `POST /write-file`
Writes a print job securely to the configured `LISTEN_DIR`.

- **Method**: `POST`
- **Payload Schema (JSON)**:
  ```json
  {
    "content": "The text content of your print job",
    "filename": "printjob.txt",
    "api_key": "AC/DC1979ortegalab"
  }
  ```

**Notes on behavior**:
- If the `api_key` is incorrect, a `401 Unauthorized` error is returned.
- The `filename` will be sanitized (stripped of directory paths) to prevent path traversal attacks.
- A `.txt` extension will be automatically appended to the filename if one is not provided.
