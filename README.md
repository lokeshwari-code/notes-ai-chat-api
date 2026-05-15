# Notes & AI Chat API

A FastAPI-based Notes & AI Chat API using Groq integration.

## Features

- Create notes
- Retrieve notes
- AI chat responses
- Multiple response modes:
  - teacher
  - concise
  - creative

---

## Tech Stack

- Python
- FastAPI
- Pydantic
- Groq API
- Uvicorn

---

## Installation

### Clone Repository

```bash
git clone https://github.com/lokeshwari-code/notes-ai-chat-api.git
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Add API Key

Create `.env`

```env
GROQ_API_KEY=your_api_key
```

---

## Run Server

```bash
uvicorn main:app --reload
```

---

## Swagger UI

Open:

```text
http://127.0.0.1:8000/docs
```

---

## Chat Example

```json
{
  "message": "Explain API",
  "mode": "teacher"
}
```

---

## Response Modes

- teacher
- concise
- creative

---

## Author

Lokeshwari
