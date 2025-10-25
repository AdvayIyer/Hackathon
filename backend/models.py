from pydantic import BaseModel
from typing import Optional, List, Literal
from datetime import datetime


class TranscriptionRequest(BaseModel):
    audio_data: str  # base64 encoded audio
    language: Optional[str] = "en"


class TranscriptionResponse(BaseModel):
    text: str
    language: str
    timestamp: datetime


class TranslationRequest(BaseModel):
    text: str
    source_language: str = "auto"
    target_language: str


class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str
    source_language: str
    target_language: str


class ContentTransformRequest(BaseModel):
    text: str
    transform_type: Literal["image", "audio", "game", "flashcard", "quiz"]
    language: Optional[str] = "en"
    additional_params: Optional[dict] = {}


class ImageTransformResponse(BaseModel):
    image_url: Optional[str] = None
    image_data: Optional[str] = None  # base64 encoded
    prompt_used: str
    description: str


class AudioTransformResponse(BaseModel):
    audio_url: Optional[str] = None
    audio_data: Optional[str] = None  # base64 encoded
    duration: Optional[float] = None
    format: str


class GameTransformResponse(BaseModel):
    game_type: str
    game_data: dict
    instructions: str


class FlashcardResponse(BaseModel):
    cards: List[dict]
    total_cards: int


class QuizResponse(BaseModel):
    questions: List[dict]
    total_questions: int


class HighlightRequest(BaseModel):
    highlighted_text: str
    full_context: str
    transform_type: Literal["image", "audio", "game", "flashcard", "quiz"]
    language: Optional[str] = "en"


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
