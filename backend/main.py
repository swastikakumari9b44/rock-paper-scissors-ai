from typing import List
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from RPS import player

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PlayRequest(BaseModel):
    user_move: str
    history: List[str] = []

@app.post("/play")
def play_game(request: PlayRequest):
    # Pass history to player logic
    ai_move = player(request.user_move, request.history)

    result = ""
    if request.user_move == ai_move:
        result = "Tie"
    elif (
        (request.user_move == "R" and ai_move == "S") or
        (request.user_move == "P" and ai_move == "R") or
        (request.user_move == "S" and ai_move == "P")
    ):
        result = "You Win"
    else:
        result = "AI Wins"

    return {
        "user": request.user_move,
        "ai": ai_move,
        "result": result
    }