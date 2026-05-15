from pydantic import BaseModel, Field

class Note(BaseModel):

    title: str = Field(min_length=3)

    content: str

class ChatRequest(BaseModel):

    message: str = Field(min_length=1)

    mode: str