from openai import OpenAI
from anthropic import Anthropic
from config import settings
import json
import logging
from typing import Dict, Any, List
import base64
import httpx

logger = logging.getLogger(__name__)


class ContentTransformService:
    def __init__(self):
        self.openai_client = OpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None
        self.anthropic_client = Anthropic(api_key=settings.anthropic_api_key) if settings.anthropic_api_key else None

    async def transform_to_image(self, text: str, language: str = "en") -> Dict[str, Any]:
        """Generate an educational image based on the text"""
        try:
            if not self.openai_client:
                raise Exception("OpenAI API key not configured")

            # Create an educational prompt
            prompt = f"Create an educational illustration for a classroom setting that visualizes this concept: {text}. Make it clear, colorful, and suitable for learning."

            response = self.openai_client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size="1024x1024",
                quality="standard",
                n=1,
            )

            image_url = response.data[0].url

            return {
                "image_url": image_url,
                "image_data": None,  # Could download and convert to base64 if needed
                "prompt_used": prompt,
                "description": text
            }

        except Exception as e:
            logger.error(f"Image generation error: {str(e)}")
            raise Exception(f"Failed to generate image: {str(e)}")

    async def transform_to_audio(self, text: str, language: str = "en") -> Dict[str, Any]:
        """Convert text to speech"""
        try:
            if not self.openai_client:
                raise Exception("OpenAI API key not configured")

            # Use OpenAI TTS
            response = self.openai_client.audio.speech.create(
                model="tts-1",
                voice="alloy",  # Can be made configurable
                input=text
            )

            # Convert to base64
            audio_bytes = response.content
            audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')

            return {
                "audio_url": None,
                "audio_data": audio_base64,
                "duration": None,
                "format": "mp3"
            }

        except Exception as e:
            logger.error(f"Audio generation error: {str(e)}")
            raise Exception(f"Failed to generate audio: {str(e)}")

    async def transform_to_game(self, text: str, language: str = "en") -> Dict[str, Any]:
        """Create an interactive game based on the text"""
        try:
            client = self.anthropic_client if self.anthropic_client else None
            if not client:
                raise Exception("Anthropic API key not configured")

            prompt = f"""Based on this educational content: "{text}"

Create an interactive learning game in JSON format. The game should help students learn this concept.
Choose the most appropriate game type from: word_match, fill_in_blank, drag_and_drop, or memory_game.

Return ONLY valid JSON with this structure:
{{
    "game_type": "type_name",
    "title": "Game Title",
    "instructions": "How to play",
    "items": [...],
    "correct_answers": [...] or {{}},
    "difficulty": "easy|medium|hard"
}}

For word_match: items should be [{{"term": "x", "definition": "y"}}]
For fill_in_blank: items should be [{{"sentence": "...", "blank_position": 0, "answer": "..."}}]
For drag_and_drop: items should be [{{"category": "x", "item": "y"}}]
For memory_game: items should be [{{"pair_id": 1, "content": "x"}}]"""

            message = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )

            game_data = json.loads(message.content[0].text)

            return {
                "game_type": game_data.get("game_type", "word_match"),
                "game_data": game_data,
                "instructions": game_data.get("instructions", "Play and learn!")
            }

        except Exception as e:
            logger.error(f"Game generation error: {str(e)}")
            # Return a simple fallback game
            return self._create_fallback_game(text)

    async def transform_to_flashcards(self, text: str, language: str = "en") -> Dict[str, Any]:
        """Create flashcards from the text"""
        try:
            client = self.anthropic_client if self.anthropic_client else None
            if not client:
                raise Exception("Anthropic API key not configured")

            prompt = f"""Based on this educational content: "{text}"

Create a set of flashcards to help students learn. Return ONLY valid JSON with this structure:
{{
    "cards": [
        {{"front": "Question or term", "back": "Answer or definition", "category": "optional"}},
        ...
    ]
}}

Create 5-10 flashcards that cover the key concepts."""

            message = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )

            flashcard_data = json.loads(message.content[0].text)
            cards = flashcard_data.get("cards", [])

            return {
                "cards": cards,
                "total_cards": len(cards)
            }

        except Exception as e:
            logger.error(f"Flashcard generation error: {str(e)}")
            raise Exception(f"Failed to generate flashcards: {str(e)}")

    async def transform_to_quiz(self, text: str, language: str = "en") -> Dict[str, Any]:
        """Create a quiz from the text"""
        try:
            client = self.anthropic_client if self.anthropic_client else None
            if not client:
                raise Exception("Anthropic API key not configured")

            prompt = f"""Based on this educational content: "{text}"

Create a quiz to test student understanding. Return ONLY valid JSON with this structure:
{{
    "questions": [
        {{
            "question": "Question text",
            "type": "multiple_choice|true_false|short_answer",
            "options": ["A", "B", "C", "D"],
            "correct_answer": "A",
            "explanation": "Why this is correct"
        }},
        ...
    ]
}}

Create 5-7 questions of varying difficulty."""

            message = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )

            quiz_data = json.loads(message.content[0].text)
            questions = quiz_data.get("questions", [])

            return {
                "questions": questions,
                "total_questions": len(questions)
            }

        except Exception as e:
            logger.error(f"Quiz generation error: {str(e)}")
            raise Exception(f"Failed to generate quiz: {str(e)}")

    def _create_fallback_game(self, text: str) -> Dict[str, Any]:
        """Create a simple fallback game if AI generation fails"""
        words = text.split()[:10]
        return {
            "game_type": "word_match",
            "game_data": {
                "title": "Word Matching Game",
                "instructions": "Match the words with their positions",
                "items": [{"term": word, "definition": f"Position {i+1}"} for i, word in enumerate(words)],
                "difficulty": "easy"
            },
            "instructions": "Match the words with their positions in the original text"
        }
