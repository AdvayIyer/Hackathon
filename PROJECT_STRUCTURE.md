# Project Structure

```
Hackathon/
│
├── backend/                          # Python FastAPI Backend
│   ├── services/                     # Business Logic Services
│   │   ├── __init__.py              # Services package init
│   │   ├── transcription_service.py # Voice-to-text (Whisper/Google)
│   │   ├── translation_service.py   # Multi-language translation
│   │   ├── content_transform_service.py  # AI transformations
│   │   └── websocket_service.py     # WebSocket manager
│   │
│   ├── main.py                      # FastAPI application & endpoints
│   ├── models.py                    # Pydantic request/response models
│   ├── config.py                    # Configuration & settings
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment variables template
│   ├── .gitignore                   # Git ignore rules
│   └── test_api.py                  # API testing script
│
├── frontend/                         # React Frontend
│   ├── src/
│   │   ├── App.jsx                  # Main application component
│   │   ├── main.jsx                 # React entry point
│   │   └── index.css                # Global styles
│   │
│   ├── index.html                   # HTML template
│   ├── package.json                 # Node dependencies & scripts
│   ├── vite.config.js              # Vite configuration
│   └── .gitignore                   # Git ignore rules
│
├── README.md                         # Main documentation
├── QUICKSTART.md                     # Quick start guide
├── S2_DEV_INTEGRATION.md            # WebSocket integration guide
├── PROJECT_STRUCTURE.md             # This file
├── setup.bat                        # Windows setup script
└── setup.sh                         # Mac/Linux setup script
```

## Component Details

### Backend Services

#### transcription_service.py
- **Purpose**: Convert audio to text
- **Technologies**: OpenAI Whisper API, Google Speech Recognition
- **Key Methods**:
  - `transcribe_audio()`: Main transcription method
  - `_transcribe_with_whisper()`: OpenAI Whisper implementation
  - `_transcribe_with_google()`: Fallback to Google SR

#### translation_service.py
- **Purpose**: Translate text between languages
- **Technologies**: Google Translate (deep-translator)
- **Key Methods**:
  - `translate_text()`: Translate with auto-detection
  - `get_supported_languages()`: List available languages
  - `_detect_language()`: Auto language detection

#### content_transform_service.py
- **Purpose**: Transform text into educational formats
- **Technologies**: OpenAI (images/audio), Anthropic Claude (games/quizzes)
- **Key Methods**:
  - `transform_to_image()`: DALL-E image generation
  - `transform_to_audio()`: Text-to-speech
  - `transform_to_game()`: Interactive game creation
  - `transform_to_flashcards()`: Study flashcards
  - `transform_to_quiz()`: Quiz generation

#### websocket_service.py
- **Purpose**: Real-time client-server communication
- **Technologies**: WebSockets, s2.dev ready
- **Key Methods**:
  - `connect()`: Register new client
  - `disconnect()`: Remove client
  - `send_personal_message()`: Send to specific client
  - `broadcast()`: Send to all clients
  - `handle_message()`: Process incoming messages

### Backend Core Files

#### main.py
- FastAPI application setup
- CORS middleware configuration
- All REST API endpoints
- WebSocket endpoint
- Service initialization
- Error handling

#### models.py
- Pydantic models for request/response validation
- Type safety and automatic documentation
- Models include:
  - Transcription (request/response)
  - Translation (request/response)
  - Content transformations (multiple response types)
  - Error responses

#### config.py
- Environment variable management
- Settings validation
- Configuration inheritance
- CORS origins parsing

### Frontend Components

#### App.jsx
- Main React component
- State management
- WebSocket connection handling
- UI rendering
- API calls
- Audio recording logic

#### main.jsx
- React application bootstrap
- DOM rendering
- Strict mode wrapper

#### index.css
- Global styles
- Responsive design
- Component styling
- Theme variables

### API Endpoints

#### Transcription
```
POST /api/transcribe          - Transcribe base64 audio
POST /api/transcribe/file     - Transcribe uploaded file
```

#### Translation
```
POST /api/translate           - Translate text
GET  /api/languages           - Get supported languages
```

#### Transformations
```
POST /api/transform/image      - Generate image
POST /api/transform/audio      - Generate audio
POST /api/transform/game       - Create game
POST /api/transform/flashcards - Create flashcards
POST /api/transform/quiz       - Create quiz
```

#### Highlight
```
POST /api/highlight/transform  - Transform selected text
```

#### WebSocket
```
WS   /ws/{client_id}          - WebSocket connection
GET  /ws/stats                - Connection statistics
GET  /ws/session/{client_id}  - Session data
```

#### System
```
GET  /                        - API info
GET  /health                  - Health check
GET  /docs                    - API documentation (Swagger)
GET  /redoc                   - API documentation (ReDoc)
```

## Data Flow

### Voice to Text Flow
```
User speaks → Browser MediaRecorder → Audio Blob → Base64 →
Backend API → Whisper/Google → Text → Frontend Display
```

### Translation Flow
```
Transcribed Text → Translation API → Google Translate →
Translated Text → Frontend Display
```

### Transformation Flow
```
Selected/Full Text → Transform API → AI Service
(OpenAI/Anthropic) → Generated Content → Frontend Display
```

### WebSocket Flow
```
Frontend Event → WebSocket Message → Backend Handler →
Process → Response → WebSocket → Frontend Update
```

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.8+
- **AI Services**:
  - OpenAI (Whisper, DALL-E, TTS)
  - Anthropic (Claude)
  - Google Translate
- **Real-time**: WebSockets
- **Validation**: Pydantic

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Language**: JavaScript (JSX)
- **Styling**: CSS
- **APIs**: Fetch API, WebSocket API

### DevOps
- **Package Management**: pip, npm
- **Environment**: .env files
- **Version Control**: Git
- **Deployment Ready**: Docker-ready structure

## Extension Points

### Adding New Transformations

1. Add method to `content_transform_service.py`:
```python
async def transform_to_new_format(self, text: str, language: str):
    # Implementation
    pass
```

2. Create response model in `models.py`:
```python
class NewFormatResponse(BaseModel):
    # Fields
    pass
```

3. Add endpoint in `main.py`:
```python
@app.post("/api/transform/new-format")
async def transform_to_new_format(request: ContentTransformRequest):
    # Implementation
    pass
```

4. Update frontend `App.jsx`:
```javascript
const transformToNewFormat = async () => {
    // Implementation
}
```

### Adding New Languages

Languages are automatically supported via Google Translate.
Check available languages: `GET /api/languages`

### Adding User Authentication

1. Add auth middleware to FastAPI
2. Implement JWT tokens
3. Add user model and database
4. Protect endpoints with dependencies
5. Update frontend with login/signup

### Database Integration

1. Add SQLAlchemy/MongoDB to `requirements.txt`
2. Create database models
3. Add database connection to `config.py`
4. Implement CRUD operations
5. Store sessions, transcriptions, transformations

## Performance Considerations

- **Caching**: Add Redis for API response caching
- **Queue**: Use Celery for long-running tasks
- **CDN**: Serve static assets via CDN
- **Compression**: Enable gzip compression
- **Rate Limiting**: Add rate limiting middleware
- **Monitoring**: Add logging and monitoring (Sentry, etc.)

## Security Considerations

- API keys stored in environment variables
- CORS configured for specific origins
- Input validation via Pydantic
- WebSocket client ID validation
- HTTPS recommended for production
- Rate limiting recommended
- API key rotation policy needed
