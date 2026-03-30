from typing import List, Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.inference.qwen_runner import QwenRunner
from configs.model_config import MODEL_NAME, DTYPE, GEN_CONFIG

app = FastAPI(title="Local LLM Lab", description="A local LLM service")

runner = QwenRunner(MODEL_NAME, DTYPE)

class GenerateRequest(BaseModel):
    prompt: str
    max_new_tokens: int = 500
    temperature: float = 0.7
    top_p: float = 0.9
    do_sample: bool = True

class ChatMessage(BaseModel):
    role: Literal["user", "assistant", "system"]
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage] = Field(default_factory=list)
    max_new_tokens: int = 500
    temperature: float = 0.7
    top_p: float = 0.9
    do_sample: bool = True

@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL_NAME}

@app.post("/generate")
async def generate(request: GenerateRequest):
    get_config = {
        "max_new_tokens": request.max_new_tokens,
        "temperature": request.temperature,
        "top_p": request.top_p,
        "do_sample": request.do_sample,
    }
    output = runner.generate(request.prompt, get_config)
    return {"model": MODEL_NAME, "output": output}

@app.post("/chat")
async def chat(request: ChatRequest):
    get_config = {
        "max_new_tokens": request.max_new_tokens,
        "temperature": request.temperature,
        "top_p": request.top_p,
        "do_sample": request.do_sample,
    }
    messsages = [m.model_dump() for m in request.messages]
    output = runner.chat(messsages, get_config)
    return {"model": MODEL_NAME, "output": output}