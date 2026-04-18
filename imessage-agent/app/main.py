from fastapi import FastAPI, Request
from app.agent import handle_message

app = FastAPI()

@app.post("/message")
async def receive_message(req: Request):
    data = await req.json()
    user_message = data.get("message", "")
    user_id = data.get("userId", "default_user")

    response = await handle_message(user_message)
    
    return {"reply": response}

@app.get("/health")
async def health():
    return {"status": "ok"}
