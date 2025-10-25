from fastapi import FastAPI, HTTPException, File, UploadFile, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging
from datetime import datetime
import uuid

from config import settings
from models import (
    TranscriptionRequest, TranscriptionResponse,
    TranslationRequest, TranslationResponse,
    ContentTransformRequest, ImageTransformResponse,
    AudioTransformResponse, GameTransformResponse,
    FlashcardResponse, QuizResponse,
    HighlightRequest, ErrorResponse
)
from services.transcription_service import TranscriptionService
from services.translation_service import TranslationService
from services.content_transform_service import ContentTransformService
from services.websocket_service import ws_manager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Service instances
transcription_service = None
translation_service = None
content_transform_service = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global transcription_service, translation_service, content_transform_service
    logger.info("Initializing services...")
    transcription_service = TranscriptionService()
    translation_service = TranslationService()
    content_transform_service = ContentTransformService()
    logger.info("Services initialized successfully")
    yield
    # Shutdown
    logger.info("Shutting down services...")


app = FastAPI(
    title="Educational Learning System API",
    description="Backend API for voice-based learning with multi-format transformations",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "Educational Learning System API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "transcription": transcription_service is not None,
            "translation": translation_service is not None,
            "content_transform": content_transform_service is not None
        },
        "api_keys_configured": {
            "openai": bool(settings.openai_api_key),
            "anthropic": bool(settings.anthropic_api_key)
        }
    }


# Transcription Endpoints
@app.post("/api/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(request: TranscriptionRequest):
    """Transcribe audio to text"""
    try:
        text, detected_lang = await transcription_service.transcribe_audio(
            request.audio_data,
            request.language
        )

        return TranscriptionResponse(
            text=text,
            language=detected_lang,
            timestamp=datetime.now()
        )

    except Exception as e:
        logger.error(f"Transcription failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/transcribe/file")
async def transcribe_audio_file(file: UploadFile = File(...), language: str = "en"):
    """Transcribe audio file to text"""
    try:
        import base64
        audio_bytes = await file.read()
        audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')

        text, detected_lang = await transcription_service.transcribe_audio(
            audio_base64,
            language
        )

        return TranscriptionResponse(
            text=text,
            language=detected_lang,
            timestamp=datetime.now()
        )

    except Exception as e:
        logger.error(f"File transcription failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Translation Endpoints
@app.post("/api/translate", response_model=TranslationResponse)
async def translate_text(request: TranslationRequest):
    """Translate text to target language"""
    try:
        translated_text, source_lang = await translation_service.translate_text(
            request.text,
            request.source_language,
            request.target_language
        )

        return TranslationResponse(
            original_text=request.text,
            translated_text=translated_text,
            source_language=source_lang,
            target_language=request.target_language
        )

    except Exception as e:
        logger.error(f"Translation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/languages")
async def get_supported_languages():
    """Get list of supported languages for translation"""
    try:
        languages = translation_service.get_supported_languages()
        return {"languages": languages}
    except Exception as e:
        logger.error(f"Failed to get languages: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Content Transformation Endpoints
@app.post("/api/transform/image", response_model=ImageTransformResponse)
async def transform_to_image(request: ContentTransformRequest):
    """Transform text to educational image"""
    try:
        result = await content_transform_service.transform_to_image(
            request.text,
            request.language
        )
        return ImageTransformResponse(**result)

    except Exception as e:
        logger.error(f"Image transformation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/transform/audio", response_model=AudioTransformResponse)
async def transform_to_audio(request: ContentTransformRequest):
    """Transform text to audio (text-to-speech)"""
    try:
        result = await content_transform_service.transform_to_audio(
            request.text,
            request.language
        )
        return AudioTransformResponse(**result)

    except Exception as e:
        logger.error(f"Audio transformation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/transform/game", response_model=GameTransformResponse)
async def transform_to_game(request: ContentTransformRequest):
    """Transform text to interactive game"""
    try:
        result = await content_transform_service.transform_to_game(
            request.text,
            request.language
        )
        return GameTransformResponse(**result)

    except Exception as e:
        logger.error(f"Game transformation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/transform/flashcards", response_model=FlashcardResponse)
async def transform_to_flashcards(request: ContentTransformRequest):
    """Transform text to flashcards"""
    try:
        result = await content_transform_service.transform_to_flashcards(
            request.text,
            request.language
        )
        return FlashcardResponse(**result)

    except Exception as e:
        logger.error(f"Flashcard transformation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/transform/quiz", response_model=QuizResponse)
async def transform_to_quiz(request: ContentTransformRequest):
    """Transform text to quiz"""
    try:
        result = await content_transform_service.transform_to_quiz(
            request.text,
            request.language
        )
        return QuizResponse(**result)

    except Exception as e:
        logger.error(f"Quiz transformation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Highlight-specific endpoint
@app.post("/api/highlight/transform")
async def transform_highlight(request: HighlightRequest):
    """Transform highlighted text to specified format"""
    try:
        content_request = ContentTransformRequest(
            text=request.highlighted_text,
            transform_type=request.transform_type,
            language=request.language,
            additional_params={"context": request.full_context}
        )

        if request.transform_type == "image":
            result = await content_transform_service.transform_to_image(
                request.highlighted_text,
                request.language
            )
            return ImageTransformResponse(**result)

        elif request.transform_type == "audio":
            result = await content_transform_service.transform_to_audio(
                request.highlighted_text,
                request.language
            )
            return AudioTransformResponse(**result)

        elif request.transform_type == "game":
            result = await content_transform_service.transform_to_game(
                request.highlighted_text,
                request.language
            )
            return GameTransformResponse(**result)

        elif request.transform_type == "flashcard":
            result = await content_transform_service.transform_to_flashcards(
                request.highlighted_text,
                request.language
            )
            return FlashcardResponse(**result)

        elif request.transform_type == "quiz":
            result = await content_transform_service.transform_to_quiz(
                request.highlighted_text,
                request.language
            )
            return QuizResponse(**result)

    except Exception as e:
        logger.error(f"Highlight transformation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# WebSocket Endpoints
@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    """
    WebSocket endpoint for real-time communication.
    This will be integrated with s2.dev for frontend connections.
    """
    await ws_manager.connect(websocket, client_id)

    try:
        while True:
            # Receive message from client
            data = await websocket.receive_json()

            # Handle the message
            await ws_manager.handle_message(client_id, data)

    except WebSocketDisconnect:
        ws_manager.disconnect(client_id)
        logger.info(f"Client {client_id} disconnected")
    except Exception as e:
        logger.error(f"WebSocket error for client {client_id}: {str(e)}")
        ws_manager.disconnect(client_id)


@app.get("/ws/stats")
async def websocket_stats():
    """Get WebSocket connection statistics"""
    return {
        "active_connections": ws_manager.get_active_connections_count(),
        "timestamp": datetime.now().isoformat()
    }


@app.get("/ws/session/{client_id}")
async def get_session_data(client_id: str):
    """Get session data for a specific client"""
    session_data = ws_manager.get_session_data(client_id)
    if session_data:
        return session_data
    raise HTTPException(status_code=404, detail="Session not found")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
