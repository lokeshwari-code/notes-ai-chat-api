from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def get_llm_response(message, mode):

    if mode == "teacher":
        prompt = f"Explain clearly like a teacher: {message}"

    elif mode == "concise":
        prompt = f"Give short answer: {message}"

    elif mode == "creative":
        prompt = f"Answer creatively: {message}"

    else:
        prompt = message

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content