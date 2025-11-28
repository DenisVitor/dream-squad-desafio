import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from agent.agent_builder import get_agent


load_dotenv()
app = FastAPI()
agent = get_agent()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    resp = agent.handle(req.message)
    return {"response": resp}


if __name__ == "__main__":
    port = int(os.getenv("APP_PORT"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
