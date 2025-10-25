"""
Services package for the Educational Learning System.

This package contains all the business logic services:
- transcription_service: Voice-to-text transcription
- translation_service: Multi-language translation
- content_transform_service: Content transformation to various learning formats
- websocket_service: Real-time WebSocket communication
"""

from .transcription_service import TranscriptionService
from .translation_service import TranslationService
from .content_transform_service import ContentTransformService
from .websocket_service import WebSocketManager, ws_manager

__all__ = [
    'TranscriptionService',
    'TranslationService',
    'ContentTransformService',
    'WebSocketManager',
    'ws_manager'
]
