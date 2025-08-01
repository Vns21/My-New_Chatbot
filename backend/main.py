from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.scraper import get_college_context
from backend.llm_engine import ask_llm


app = FastAPI()

# ✅ Allow frontend access (you can restrict this later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[""],  # You can replace "" with your frontend URL like "http://127.0.0.1:5500"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

@app.post("/query")
async def get_answer(query: Query):
    context = get_college_context()
    response = ask_llm(query.question, context)
    return {"answer": response}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.scraper import get_college_context
from backend.llm_engine import ask_llm

app = FastAPI()

# ✅ Allow frontend access (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Load website content ONCE at startup
context = get_college_context()

# ✅ Input schema
class Query(BaseModel):
    question: str

# ✅ Endpoint to ask questions
@app.post("/query")
async def get_answer(query: Query):
    response = ask_llm(query.question, context)
    return {"answer": response}