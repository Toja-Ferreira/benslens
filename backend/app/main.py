import os
from dataclasses import asdict
from functools import lru_cache
from typing import Annotated, Any, Literal

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from app import agent

app = FastAPI(title="benslens")


@lru_cache
def get_engine() -> Engine:
    return create_engine(os.environ["DATABASE_URL"], pool_pre_ping=True, connect_args={"connect_timeout": 3})


@app.get("/health")
def health(engine: Annotated[Engine, Depends(get_engine)]) -> dict[str, str]:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="database unreachable") from None
    return {"status": "ok"}


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=2000)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=20)


@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, Any]:
    if not agent.configured():
        raise HTTPException(status_code=503, detail="no language model configured (see .env.example)")
    try:
        answer = agent.run([m.model_dump() for m in request.messages], agent.http_ask)
    except (OSError, ValueError, KeyError):  # server down, bad reply, or a rejected key
        raise HTTPException(status_code=502, detail="the language model did not answer") from None
    return asdict(answer)
