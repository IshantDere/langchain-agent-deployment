from fastapi import FastAPI
from pydantic import BaseModel
from agents.agent import agent

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        result = agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": req.message
                }
            ]
        })

        return {
            "status": "success",
            "output": result["messages"][-1].content
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }