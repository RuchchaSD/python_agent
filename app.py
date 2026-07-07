"""Minimal WSO2 Agent Manager platform-hosted Chat Agent (Phase 1).

Implements the v0.18.x Chat Agent contract:
  POST /chat  -> request {message, session_id, context} / response {response}
Returns a static/echo response for now (no LLM yet) so we can prove the
platform-hosted deploy + auto-instrumentation lifecycle end to end.
"""
from typing import Any, Optional

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="phase1-chat-agent")


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    context: Optional[Any] = None


class ChatResponse(BaseModel):
    response: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> ChatResponse:
    # Static/echo response for Phase 1 — no LLM call yet.
    return ChatResponse(response=f"Hello from the platform-hosted agent. You said: {req.message}")
