# Educational Learning System

A voice-based educational platform that transforms spoken content into multiple learning formats using AI. Perfect for classroom environments and interactive learning.

## Features

- **Voice-to-Text**: Real-time transcription of audio input
- **Multi-Language Translation**: Translate content to any supported language
- **Content Transformation**: Convert text into:
  - Educational images (using DALL-E)
  - Audio narration (text-to-speech)
  - Interactive games
  - Flashcards
  - Quizzes
- **Real-time Communication**: WebSocket support for live updates (s2.dev integration ready)
- **Highlight & Transform**: Select specific portions of text to transform

## Architecture

```
├── backend/                 # Python FastAPI backend
│   ├── services/           # Business logic services
│   │   ├── transcription_service.py
│   │   ├── translation_service.py
│   │   ├── content_transform_service.py
│   │   └── websocket_service.py
│   ├── main.py            # FastAPI application
│   ├── models.py          # Pydantic models
│   ├── config.py          # Configuration
│   └── requirements.txt   # Python dependencies
│
└── frontend/              # React frontend
    ├── src/
    │   ├── App.jsx        # Main application
    │   ├── main.jsx       # Entry point
    │   └── index.css      # Styles
    └── package.json       # Node dependencies
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file from the example:
```bash
cp .env.example .env
```

5. Add your API keys to `.env`:
```env
OPENAI_API_KEY=your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
S2_DEV_URL=wss://your-s2-dev-instance.s2.dev
```

6. Run the backend:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## API Endpoints

### Transcription
- `POST /api/transcribe` - Transcribe base64 audio
- `POST /api/transcribe/file` - Transcribe audio file

### Translation
- `POST /api/translate` - Translate text
- `GET /api/languages` - Get supported languages

### Transformations
- `POST /api/transform/image` - Generate educational image
- `POST /api/transform/audio` - Generate audio narration
- `POST /api/transform/game` - Create interactive game
- `POST /api/transform/flashcards` - Create flashcards
- `POST /api/transform/quiz` - Create quiz

### Highlight Transform
- `POST /api/highlight/transform` - Transform highlighted text

### WebSocket
- `WS /ws/{client_id}` - WebSocket connection
- `GET /ws/stats` - Connection statistics
- `GET /ws/session/{client_id}` - Get session data

## WebSocket Integration with s2.dev

The system is prepared for s2.dev WebSocket integration. To connect:

1. Set up your s2.dev instance
2. Update the `S2_DEV_URL` in `.env`
3. Update `WS_URL` in `frontend/src/App.jsx` to your s2.dev URL
4. The WebSocket manager handles real-time communication between frontend and backend

### WebSocket Message Format

**Client to Server:**
```json
{
  "type": "transcription|translation|transformation",
  "data": { ... }
}
```

**Server to Client:**
```json
{
  "type": "transcription_update|translation_update|transformation_result|confirmation|error",
  "data": { ... },
  "timestamp": "2024-01-01T00:00:00"
}
```

## Usage

1. **Start Recording**: Click "Start Recording" to capture audio
2. **View Transcription**: See real-time transcription of your speech
3. **Translate**: Select a target language and click "Translate"
4. **Transform Content**:
   - Select text by highlighting
   - Choose a transformation type (image, audio, game, flashcards, quiz)
   - View the generated learning material

## AI Services Used

- **OpenAI Whisper**: Audio transcription
- **OpenAI DALL-E**: Image generation
- **OpenAI TTS**: Text-to-speech
- **Claude (Anthropic)**: Game, flashcard, and quiz generation
- **Google Translate**: Text translation

## Development

### Adding New Transformations

1. Add new transformation logic to `content_transform_service.py`
2. Create new endpoint in `main.py`
3. Update frontend `App.jsx` to call the new endpoint
4. Add UI components for displaying results

### Customizing WebSocket Behavior

Edit `services/websocket_service.py` to customize:
- Message handling
- Session management
- Broadcasting logic
- s2.dev integration

## Future Enhancements

- [ ] Support for multiple users in classroom mode
- [ ] Save and export learning sessions
- [ ] Additional game types
- [ ] PDF and document upload
- [ ] Video generation
- [ ] Screen sharing for remote learning
- [ ] Analytics dashboard

## License

MIT

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.
