# Backend Wizards — Stage 0 (Dynamic Profile Endpoint)

## Overview
This FastAPI project implements a `/me` endpoint that returns profile information and a dynamic cat fact from the Cat Facts API.

## 🧠 Tech Stack
- Python 3.13+
- FastAPI
- sqlmodel
- pydantic_settings
- Requests


##  Endpoint
**GET** `/me`

### Example Response
```json
{
  "status": "success",
  "user": {
    "name": "Ali Abubakar Muhammad",
    "email": "example@gmail.com",
    "stack": "Python/FastApi"
  },
  "timestamp": "2025-10-19T11:48:16.801150+00:00",
  "fact": "A steady diet of dog food may cause blindness in your cat - it lacks taurine."
}


## Setup Instructions

Step 1: Clone the repository

git clone https://github.com/zillone/backend-wizard-stage0.git
cd backend-wizard-stage0

Step 2: Create and activate virtual environment

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate


Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Create a .env file

Inside the project folder, create a .env file and add:

EMAIL=your_email@example.com
FULLNAME=Your fullname
STACK=Your stack

Step 5: Run the development server

fastapi dev

Then visit:

http://127.0.0.1:8000/me



