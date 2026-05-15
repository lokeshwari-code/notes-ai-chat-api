from fastapi import FastAPI, HTTPException
from typing import List
from models import Note, ChatRequest
from services import get_llm_response

app = FastAPI(title="Notes & AI Chat API")

notes_db: List[Note] = []
chat_history = []

@app.post("/notes", response_model=Note)
async def create_note(note: Note):
    note.id = len(notes_db) + 1
    notes_db.append(note)
    return note

@app.get("/notes", response_model=List[Note])
async def get_notes():
    return notes_db



@app.get("/chat")
async def get_chat_history():
    return chat_history  
@app.post("/chat")
async def chat_with_ai(request: ChatRequest):

    try:

        if not request.message.strip():
            raise HTTPException(
                status_code=400,
                detail="Message cannot be empty"
            )

        answer = get_llm_response(
            request.message,
            request.mode
        )

        response_data = {
            "message": request.message,
            "mode": request.mode,
            "response": answer
        }

        chat_history.append(response_data)

        return response_data

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )