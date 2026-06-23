from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SUPABASE_URL = "https://frzagccszydwqauxwbiy.supabase.co"
SUPABASE_KEY = "sb_publishable_Z8bA0NZtgvp39DyZlY5GSQ_KmMTWFxt"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


@app.get("/")
def root():
    return {"message": "server running"}


@app.get("/word")
def get_words():
    data = supabase.table("word").select("*").execute()
    return data.data
