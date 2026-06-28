from pydantic import BaseModel, Field


class NextWordRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="Text typed by the user")
    num_words: int = Field(default=2, ge=1, le=8, description="Number of words to suggest")
    max_new_tokens: int = Field(default=8, ge=1, le=32, description="Maximum tokens to generate")
    temperature: float = Field(default=0.0, ge=0.0, le=2.0, description="0.0 gives deterministic output")
    top_k: int = Field(default=50, ge=1, le=200, description="Limit token choices to top K")


class NextWordResponse(BaseModel):
    prompt: str
    suggestion: str


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
