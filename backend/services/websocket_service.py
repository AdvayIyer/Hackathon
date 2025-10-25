import asyncio
import json
import logging
from typing import Dict, Set, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class WebSocketManager:
    """
    WebSocket manager for handling real-time connections.
    This will be used to integrate with s2.dev for frontend-backend communication.
    """

    def __init__(self):
        self.active_connections: Dict[str, any] = {}
        self.session_data: Dict[str, dict] = {}

    async def connect(self, websocket, client_id: str):
        """Register a new WebSocket connection"""
        await websocket.accept()
        self.active_connections[client_id] = websocket
        self.session_data[client_id] = {
            "connected_at": datetime.now().isoformat(),
            "transcriptions": [],
            "transformations": []
        }
        logger.info(f"Client {client_id} connected. Active connections: {len(self.active_connections)}")

    def disconnect(self, client_id: str):
        """Remove a WebSocket connection"""
        if client_id in self.active_connections:
            del self.active_connections[client_id]
        if client_id in self.session_data:
            del self.session_data[client_id]
        logger.info(f"Client {client_id} disconnected. Active connections: {len(self.active_connections)}")

    async def send_personal_message(self, message: dict, client_id: str):
        """Send a message to a specific client"""
        if client_id in self.active_connections:
            try:
                websocket = self.active_connections[client_id]
                await websocket.send_json(message)
            except Exception as e:
                logger.error(f"Error sending message to {client_id}: {str(e)}")
                self.disconnect(client_id)

    async def broadcast(self, message: dict, exclude: Optional[str] = None):
        """Broadcast a message to all connected clients"""
        for client_id in list(self.active_connections.keys()):
            if client_id != exclude:
                await self.send_personal_message(message, client_id)

    async def handle_message(self, client_id: str, message: dict):
        """
        Handle incoming WebSocket messages.
        This is where you would integrate with s2.dev routing logic.
        """
        try:
            message_type = message.get("type")
            data = message.get("data", {})

            logger.info(f"Received message from {client_id}: {message_type}")

            # Store in session
            if message_type == "transcription":
                self.session_data[client_id]["transcriptions"].append({
                    "text": data.get("text"),
                    "timestamp": datetime.now().isoformat()
                })

            elif message_type == "transformation":
                self.session_data[client_id]["transformations"].append({
                    "type": data.get("transform_type"),
                    "text": data.get("text"),
                    "timestamp": datetime.now().isoformat()
                })

            # Echo back confirmation
            await self.send_personal_message({
                "type": "confirmation",
                "message": f"Received {message_type}",
                "timestamp": datetime.now().isoformat()
            }, client_id)

        except Exception as e:
            logger.error(f"Error handling message from {client_id}: {str(e)}")
            await self.send_personal_message({
                "type": "error",
                "error": str(e)
            }, client_id)

    async def send_transcription_update(self, client_id: str, transcription_data: dict):
        """Send transcription update to client"""
        await self.send_personal_message({
            "type": "transcription_update",
            "data": transcription_data,
            "timestamp": datetime.now().isoformat()
        }, client_id)

    async def send_transformation_result(self, client_id: str, transformation_data: dict):
        """Send transformation result to client"""
        await self.send_personal_message({
            "type": "transformation_result",
            "data": transformation_data,
            "timestamp": datetime.now().isoformat()
        }, client_id)

    async def send_translation_update(self, client_id: str, translation_data: dict):
        """Send translation update to client"""
        await self.send_personal_message({
            "type": "translation_update",
            "data": translation_data,
            "timestamp": datetime.now().isoformat()
        }, client_id)

    def get_session_data(self, client_id: str) -> Optional[dict]:
        """Get session data for a client"""
        return self.session_data.get(client_id)

    def get_active_connections_count(self) -> int:
        """Get number of active connections"""
        return len(self.active_connections)


# Global instance
ws_manager = WebSocketManager()
