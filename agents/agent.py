import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

load_dotenv()

research_instructions = """
You are a professional AI research assistant.
Give accurate and helpful answers.
"""

# Read values from .env
MODEL_NAME = os.getenv("MODEL_NAME")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model
model = ChatGroq(
    model=MODEL_NAME,
    temperature=0.7,
    groq_api_key=GROQ_API_KEY
)

# Agent
agent = create_react_agent(
    model=model,
    tools=[],
    prompt=research_instructions
)

# Local Test
if __name__ == "__main__":
    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "What is LangGraph?"
            }
        ]
    })

    print(result["messages"][-1].content)