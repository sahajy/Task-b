from fastapi import FastAPI
from pydantic import BaseModel 
import requests

app = FastAPI()

GEMIN_API_KEY = "AIzaSyBrXGSnf360WDhq9AniRqjrqkPvHkWehgQ"

GEMIN_URL="https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

class Prompt(BaseModel):
    prompt: str

@app.post("/ask-gemini")
def ask_gemini(data:Prompt):
    payload={
        "contents": [
            {
                "parts":[
                    {"text": data.prompt}
                ]
            }
        ]        
    }

    response = requests.post(
        f"{GEMIN_URL}?KEY={GEMIN_API_KEY}",
        json=payload
    )
    result= response.json()
    if "candidates" not in result:
        return{
            "loading": False,
            "error": result
        }
    return{
        "loading": False,
        "response": result["candidates"][0]
["content"]["parts"][0]["text"]
    }