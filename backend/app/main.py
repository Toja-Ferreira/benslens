import os
import time
from collections import deque
from dataclasses import asdict
from functools import lru_cache
from threading import Lock
from typing import Annotated, Any, Literal

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from app import agent

app = FastAPI(title="benslens")

# Each question can cost several calls to a paid model, so the limit is on everyone together.
# shortcut: kept in memory, per process, and one caller can use it all up; before going public, put a
# per-client limit in front (proxy or Redis).
CHAT_LIMITS = ((60, 10), (86_400, 200))  # (seconds, questions)
_asked: deque[float] = deque()
_asked_lock = Lock()


def limit_chat() -> None:
    now = time.monotonic()
    with _asked_lock:
        while _asked and now - _asked[0] >= CHAT_LIMITS[-1][0]:
            _asked.popleft()
        for seconds, most in CHAT_LIMITS:
            if len(_asked) >= most and (wait := seconds - (now - _asked[-most])) > 0:
                headers = {"Retry-After": str(int(wait) + 1)}
                raise HTTPException(status_code=429, detail="too many questions, try later", headers=headers)
        _asked.append(now)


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
    unverified: list[Annotated[str, Field(max_length=30)]] = Field(default=[], max_length=100)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=20)


@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, Any]:
    if not agent.configured():
        raise HTTPException(status_code=503, detail="no language model configured (see .env.example)")
    limit_chat()
    try:
        answer = agent.run([m.model_dump() for m in request.messages], agent.http_ask)
    except (OSError, ValueError, KeyError):  # server down, bad reply, or a rejected key
        raise HTTPException(status_code=502, detail="the language model did not answer") from None
    return asdict(answer)
