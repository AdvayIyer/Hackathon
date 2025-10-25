from deep_translator import GoogleTranslator
from typing import Tuple
import logging

logger = logging.getLogger(__name__)


class TranslationService:
    def __init__(self):
        self.translator = GoogleTranslator()

    async def translate_text(
        self,
        text: str,
        source_lang: str = "auto",
        target_lang: str = "en"
    ) -> Tuple[str, str]:
        """
        Translate text from source language to target language.
        Returns: (translated_text, detected_source_language)
        """
        try:
            # Detect source language if auto
            if source_lang == "auto":
                source_lang = self._detect_language(text)

            # Translate
            translator = GoogleTranslator(source=source_lang, target=target_lang)
            translated = translator.translate(text)

            return translated, source_lang

        except Exception as e:
            logger.error(f"Translation error: {str(e)}")
            raise Exception(f"Failed to translate text: {str(e)}")

    def _detect_language(self, text: str) -> str:
        """Detect the language of the text"""
        try:
            from deep_translator import single_detection
            detected = single_detection(text, api_key=None)
            return detected
        except Exception as e:
            logger.warning(f"Language detection failed: {str(e)}, defaulting to 'en'")
            return "en"

    def get_supported_languages(self) -> dict:
        """Get list of supported languages"""
        return GoogleTranslator().get_supported_languages(as_dict=True)
