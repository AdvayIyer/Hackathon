# Quick Start Guide

Get the Educational Learning System up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- OpenAI API key (for transcription, image, and audio generation)
- Anthropic API key (for game, flashcard, and quiz generation)

## Installation

### Automated Setup (Recommended)

**Windows:**
```bash
setup.bat
```

**Mac/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### Manual Setup

#### Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your API keys
```

#### Frontend

```bash
cd frontend
npm install
```

## Configuration

Edit `backend/.env` and add your API keys:

```env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

Get API keys:
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/settings/keys

## Running the Application

### Start Backend (Terminal 1)

```bash
cd backend
# Activate venv if not already activated
python main.py
```

Backend will run on `http://localhost:8000`

### Start Frontend (Terminal 2)

```bash
cd frontend
npm run dev
```

Frontend will run on `http://localhost:5173`

## First Steps

1. **Open your browser** to `http://localhost:5173`

2. **Test Voice Input:**
   - Click "Start Recording"
   - Speak into your microphone
   - Click "Stop Recording"
   - See your speech transcribed

3. **Try Translation:**
   - Select a target language from the dropdown
   - Click "Translate"
   - See the translation appear

4. **Transform Content:**
   - Highlight part of the transcribed text (or use all of it)
   - Click any transformation button:
     - **Generate Image**: Creates an educational illustration
     - **Generate Audio**: Creates a narrated audio file
     - **Create Game**: Generates an interactive learning game
     - **Create Flashcards**: Makes study flashcards
     - **Create Quiz**: Generates a quiz with questions

## Example Workflow

1. Record: "The water cycle involves evaporation, condensation, and precipitation"
2. Translate to Spanish
3. Highlight "evaporation"
4. Click "Generate Image" to see a visual representation
5. Click "Create Flashcards" to make study cards

## API Testing

You can also test the API directly:

```bash
# Check health
curl http://localhost:8000/health

# View API docs
# Open http://localhost:8000/docs in your browser
```

## WebSocket Testing

The WebSocket connection status appears in the top-right corner:
- Green "Connected" = Working
- Red "Disconnected" = Connection issue

## Common Issues

### Microphone Not Working
- Check browser permissions
- Ensure you're using HTTPS or localhost
- Try a different browser

### API Errors
- Verify API keys in `.env`
- Check API key quotas
- Review backend logs

### WebSocket Connection Failed
- Ensure backend is running
- Check that port 8000 is not blocked
- Review browser console for errors

### Dependencies Not Installing
- Update pip: `pip install --upgrade pip`
- Update npm: `npm install -g npm@latest`
- Try clearing cache: `pip cache purge` or `npm cache clean --force`

## Next Steps

- Read [README.md](README.md) for full documentation
- See [S2_DEV_INTEGRATION.md](S2_DEV_INTEGRATION.md) for WebSocket setup
- Customize the UI in `frontend/src/App.jsx`
- Add new transformations in `backend/services/content_transform_service.py`

## Support

- Check the logs in the terminal for errors
- Review the API documentation at `http://localhost:8000/docs`
- Open an issue on GitHub if you encounter problems

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [Anthropic API Reference](https://docs.anthropic.com/)

Enjoy building with the Educational Learning System!
