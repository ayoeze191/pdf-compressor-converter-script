# PDF to Word Converter API

A structured Flask REST API that converts PDF files to Word (.docx) documents.

## Tech Stack

- Python 3
- Flask
- pdfplumber
- python-docx

## Project Structure

## Setup

1. Clone the repository

```bash
git clone https://github.com/ayoeze191/pdf-to-word-flask.git
cd pdf-to-word-flask
```

2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Set up environment variables

```bash
cp .env.example .env
```

5. Run the app

```bash
python run.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### Health Check

Returns the status of the service.

### Convert PDF to Word

Upload a PDF file and receive a converted Word document.

**Request:**

- Content-Type: `multipart/form-data`
- Field: `file` (PDF file, max 20MB)

**Response:**

- Returns the converted `.docx` file as a download.

**Example with curl:**

```bash
curl -X POST http://127.0.0.1:5000/api/converter/convert \
  -F "file=@/path/to/your/file.pdf" \
  --output converted.docx
```

## Notes

- Only PDF files are accepted
- Maximum file size is 20MB
- Image-based PDFs will not convert as they contain no readable text
