# LangChain Groq Agent API

A simple LangChain + LangGraph Agent using Groq models with FastAPI and Docker support.

## Features

- LangChain Agent using `create_react_agent()`
- Groq LLM Support
- Model name loaded from `.env`
- FastAPI REST API
- Docker & Docker Compose setup
- Clean project structure

---

## Project Structure

```bash
project/
│── agents/
│   └── agent.py
│── app/
│   └── main.py
│── .env
│── requirements.txt
│── Dockerfile
│── docker-compose.yml
│── README.md