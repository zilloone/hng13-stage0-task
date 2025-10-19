from fastapi import FastAPI
from datetime import datetime, timezone
import requests
from sqlmodel import SQLModel
from config import settings
from pydantic import EmailStr


catfact_url = "https://catfact.ninja/fact"

class User(SQLModel):
    name: str 
    email: EmailStr
    stack: str 

app = FastAPI()


@app.get("/me")
def user_profile():

    try:
        response = requests.get(catfact_url, timeout=5)
        cat_fact = response.json().get("fact", "amazing cat")

    except requests.exceptions.RequestException:
        cat_fact = "Failed to fetch data at this moment"
    timestamp = datetime.now(timezone.utc).isoformat()
    data = {
        "status": "success",
        "user": User(
            name=settings.FULLNAME, email=settings.EMAIL, stack=settings.STACK
        ),
        "timestamp": timestamp,
        "fact": cat_fact
    }

    return data

    
