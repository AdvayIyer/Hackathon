import base64
import io
import speech_recognition as sr
from openai import OpenAI
from config import settings
from typing import Tuple
import logging

logger = logging.getLogger(__name__)


class TranscriptionService:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.openai_client = OpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None

    async def transcribe_audio(self, audio_base64: str, language: str = "en") -> Tuple[str, str]:
        """
        Transcribe audio from base64 encoded data.
        Returns: (transcribed_text, detected_language)
        """
        try:
            # Decode base64 audio
            audio_bytes = base64.b64decode(audio_base64)
            audio_file = io.BytesIO(audio_bytes)

            # Try OpenAI Whisper first if API key is available
            if self.openai_client:
                return await self._transcribe_with_whisper(audio_file, language)
            else:
                return await self._transcribe_with_google(audio_file, language)

        except Exception as e:
            logger.error(f"Transcription error: {str(e)}")
            raise Exception(f"Failed to transcribe audio: {str(e)}")

    async def _transcribe_with_whisper(self, audio_file: io.BytesIO, language: str) -> Tuple[str, str]:
        """Transcribe using OpenAI Whisper API"""
        try:
            # Reset file pointer to beginning
            audio_file.seek(0)
            audio_file.name = "audio.webm"  # Browser recordings are typically webm

            response = self.openai_client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                language=language if language != "auto" and language else None
            )

            transcribed_text = response.text if response.text else ""

            if not transcribed_text:
                logger.warning("Whisper returned empty transcription")
                raise Exception("No speech detected in audio")

            return transcribed_text, language

        except Exception as e:
            logger.error(f"Whisper transcription error: {str(e)}")
            raise Exception(f"Whisper API error: {str(e)}")

    async def _transcribe_with_google(self, audio_file: io.BytesIO, language: str) -> Tuple[str, str]:
        """Fallback to Google Speech Recognition"""
        try:
            with sr.AudioFile(audio_file) as source:
                audio_data = self.recognizer.record(source)

            text = self.recognizer.recognize_google(
                audio_data,
                language=language if language != "auto" else "en-US"
            )

            return text, language

        except sr.UnknownValueError:
            raise Exception("Could not understand audio")
        except sr.RequestError as e:
            raise Exception(f"Speech recognition service error: {str(e)}")
