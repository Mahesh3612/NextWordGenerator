from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.generator_service import NextWordGeneratorService
from app.schemas import HealthResponse, NextWordRequest, NextWordResponse


generator = NextWordGeneratorService(settings.resolved_generator_script_path)


@asynccontextmanager
async def lifespan(app: FastAPI):
    generator.load()
    yield


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="API service for GPT-2 next word suggestions.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
def health():
    return {
        "status": "ok",
        "model_loaded": generator.is_loaded,
    }


@app.post("/predict-next-words", response_model=NextWordResponse)
def predict_next_words(request: NextWordRequest):
    try:
        suggestion = generator.predict(
            prompt=request.prompt,
            num_words=request.num_words,
            max_new_tokens=request.max_new_tokens,
            temperature=request.temperature,
            top_k=request.top_k,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return {
        "prompt": request.prompt,
        "suggestion": suggestion,
    }
