# s2.dev WebSocket Integration Guide

This guide explains how to integrate the Educational Learning System with s2.dev for WebSocket communication between the frontend and backend.

## What is s2.dev?

s2.dev is a serverless WebSocket platform that enables real-time communication between clients and servers without managing WebSocket infrastructure.

## Integration Steps

### 1. Set Up s2.dev Account

1. Visit [s2.dev](https://s2.dev)
2. Create an account or sign in
3. Create a new WebSocket endpoint

### 2. Configure Backend

Update your `backend/.env` file with your s2.dev endpoint:

```env
S2_DEV_URL=wss://your-project.s2.dev
```

### 3. Update Backend WebSocket Handler

The backend is already set up to handle WebSocket connections. The current implementation at `/ws/{client_id}` can work with s2.dev as a relay.

#### Option A: Direct Connection (Current Setup)
Keep the existing WebSocket endpoint and use s2.dev as a proxy/relay.

#### Option B: s2.dev as Primary (Recommended for Production)

Modify `backend/services/websocket_service.py` to connect to s2.dev:

```python
import asyncio
import websockets
from config import settings

async def connect_to_s2dev():
    """Connect backend to s2.dev"""
    uri = settings.s2_dev_url
    async with websockets.connect(uri) as websocket:
        # Handle messages from s2.dev
        async for message in websocket:
            await handle_s2dev_message(message)
```

### 4. Update Frontend Configuration

Update `frontend/src/App.jsx` to use your s2.dev endpoint:

```javascript
// Replace the WS_URL constant
const WS_URL = 'wss://your-project.s2.dev'

// Update the connectWebSocket function if needed
const connectWebSocket = () => {
  const ws = new WebSocket(`${WS_URL}/${clientIdRef.current}`)
  // ... rest of the code
}
```

### 5. s2.dev Message Routing

s2.dev can route messages based on channels or topics. Here's how to structure your messages:

```javascript
// Frontend sending message
ws.send(JSON.stringify({
  channel: 'learning-session',
  type: 'transcription',
  data: {
    text: 'transcribed text',
    client_id: clientIdRef.current
  }
}))
```

Backend handling:
```python
async def handle_s2dev_message(message):
    data = json.loads(message)
    channel = data.get('channel')

    if channel == 'learning-session':
        # Route to appropriate handler
        await process_learning_message(data)
```

### 6. Authentication (Optional)

Add authentication to your s2.dev connection:

```javascript
// Frontend
const ws = new WebSocket(`${WS_URL}/${clientIdRef.current}?auth_token=${authToken}`)
```

```python
# Backend - validate token
async def authenticate_s2dev_connection(token):
    # Validate token
    return is_valid
```

## Message Flow with s2.dev

```
┌──────────┐         ┌─────────┐         ┌──────────┐
│ Frontend │ <-----> │ s2.dev  │ <-----> │ Backend  │
└──────────┘         └─────────┘         └──────────┘
     │                     │                    │
     │  1. Connect         │                    │
     │ ─────────────────>  │                    │
     │                     │  2. Register       │
     │                     │ ────────────────>  │
     │                     │                    │
     │  3. Send message    │                    │
     │ ─────────────────>  │                    │
     │                     │  4. Forward        │
     │                     │ ────────────────>  │
     │                     │                    │
     │                     │  5. Process & Send │
     │                     │ <────────────────  │
     │  6. Receive result  │                    │
     │ <─────────────────  │                    │
```

## Testing s2.dev Connection

### Test WebSocket Connection

Create a test file `test_s2dev_connection.html`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>s2.dev Test</title>
</head>
<body>
    <h1>s2.dev WebSocket Test</h1>
    <button onclick="connect()">Connect</button>
    <button onclick="sendMessage()">Send Test Message</button>
    <div id="status"></div>
    <div id="messages"></div>

    <script>
        let ws;
        const WS_URL = 'wss://your-project.s2.dev';

        function connect() {
            ws = new WebSocket(WS_URL);

            ws.onopen = () => {
                document.getElementById('status').innerHTML = 'Connected!';
                console.log('Connected to s2.dev');
            };

            ws.onmessage = (event) => {
                const msg = JSON.parse(event.data);
                const div = document.getElementById('messages');
                div.innerHTML += `<p>Received: ${JSON.stringify(msg)}</p>`;
            };

            ws.onerror = (error) => {
                console.error('WebSocket error:', error);
                document.getElementById('status').innerHTML = 'Error!';
            };
        }

        function sendMessage() {
            if (ws && ws.readyState === WebSocket.OPEN) {
                ws.send(JSON.stringify({
                    type: 'test',
                    data: { message: 'Hello s2.dev!' }
                }));
            }
        }
    </script>
</body>
</html>
```

## Production Considerations

### 1. Connection Management
- Implement reconnection logic with exponential backoff
- Handle connection timeouts
- Monitor connection health

### 2. Message Queuing
- Queue messages when disconnected
- Retry failed messages
- Implement message acknowledgment

### 3. Security
- Use WSS (secure WebSocket)
- Implement authentication tokens
- Validate all messages
- Rate limiting

### 4. Scaling
- Use s2.dev channels for multi-user support
- Implement room/session management
- Handle concurrent connections

### 5. Error Handling
```javascript
// Frontend
ws.onerror = (error) => {
  console.error('WebSocket error:', error)
  // Attempt reconnection
  setTimeout(connectWebSocket, 3000)
}

ws.onclose = (event) => {
  console.log('Connection closed:', event.code, event.reason)
  // Reconnect logic
}
```

## Advanced Features

### Broadcasting to Multiple Clients

```python
# Backend
async def broadcast_to_classroom(message, classroom_id):
    """Broadcast to all students in a classroom"""
    channel = f"classroom-{classroom_id}"
    await s2dev_client.publish(channel, message)
```

### Private Messaging

```python
# Backend
async def send_to_student(message, student_id):
    """Send message to specific student"""
    channel = f"student-{student_id}"
    await s2dev_client.publish(channel, message)
```

### Presence Detection

```python
# Track who's online
online_users = set()

async def handle_connect(client_id):
    online_users.add(client_id)
    await broadcast_user_list()

async def handle_disconnect(client_id):
    online_users.remove(client_id)
    await broadcast_user_list()
```

## Debugging

Enable debug logging:

```python
# Backend
import logging
logging.basicConfig(level=logging.DEBUG)
```

```javascript
// Frontend
const DEBUG = true;

if (DEBUG) {
  ws.onmessage = (event) => {
    console.log('Received:', event.data);
    // ... handle message
  };
}
```

## Resources

- [s2.dev Documentation](https://s2.dev/docs)
- [WebSocket API MDN](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)
- [FastAPI WebSockets](https://fastapi.tiangolo.com/advanced/websockets/)

## Support

For issues with s2.dev integration:
1. Check s2.dev status page
2. Review connection logs
3. Test with the provided HTML test file
4. Contact s2.dev support or open an issue in this repository
