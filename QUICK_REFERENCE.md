# Quick Reference Card

## 🚀 Start Everything (Copy-Paste Ready)

### Windows:

```batch
REM Terminal 1 - Backend
cd c:\Users\Advay\Hackathon\backend
venv\Scripts\activate
python main.py
```

```batch
REM Terminal 2 - Frontend (new window)
cd c:\Users\Advay\Hackathon\frontend
npm run dev
```

Then open: **http://localhost:5173**

---

### Mac/Linux:

```bash
# Terminal 1 - Backend
cd ~/Hackathon/backend
source venv/bin/activate
python main.py
```

```bash
# Terminal 2 - Frontend (new window)
cd ~/Hackathon/frontend
npm run dev
```

Then open: **http://localhost:5173**

---

## 🔑 API Keys

**File:** `backend\.env`

```env
OPENAI_API_KEY=sk-proj-your_key_here
ANTHROPIC_API_KEY=sk-ant-your_key_here
```

**Get keys:**
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/settings/keys

---

## 🧪 Quick Tests

```bash
# Test backend is running
curl http://localhost:8000/health

# Full API test
cd backend
python test_api.py

# View API docs
# Open http://localhost:8000/docs
```

---

## 📁 Key Files

```
backend/.env              ← Put your API keys here
backend/main.py           ← Main API server
backend/services/         ← Business logic
frontend/src/App.jsx      ← Main UI component
frontend/src/index.css    ← Styles (edit for design)
```

---

## 🛠️ Common Commands

```bash
# Install/reinstall backend dependencies
cd backend
pip install -r requirements.txt

# Install/reinstall frontend dependencies
cd frontend
npm install

# Run setup script
setup.bat        # Windows
./setup.sh       # Mac/Linux

# Stop servers
# Press Ctrl+C in each terminal
```

---

## 🌐 URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |
| API Docs (ReDoc) | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |

---

## 📊 API Endpoints

### Main Endpoints:
```
POST /api/transcribe              - Voice to text
POST /api/translate               - Translate text
POST /api/transform/image         - Generate image
POST /api/transform/audio         - Generate audio
POST /api/transform/game          - Create game
POST /api/transform/flashcards    - Create flashcards
POST /api/transform/quiz          - Create quiz
WS   /ws/{client_id}              - WebSocket
```

---

## 🎯 Feature Status

| Feature | OpenAI Key | Anthropic Key | No Keys |
|---------|-----------|--------------|---------|
| Voice Transcription | ✅ | | |
| Translation | | | ✅ |
| Image Generation | ✅ | | |
| Audio Generation | ✅ | | |
| Game Creation | | ✅ | |
| Flashcards | | ✅ | |
| Quizzes | | ✅ | |
| WebSocket | | | ✅ |

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Module not found" | `pip install -r requirements.txt` |
| "Port already in use" | Kill process or use different port |
| "API key not configured" | Check `backend/.env` file |
| Frontend disconnected | Restart backend |
| Microphone not working | Check browser permissions |

---

## 💾 File Structure

```
Hackathon/
├── backend/                 ← Python API
│   ├── services/           ← AI services
│   ├── main.py            ← Start here
│   ├── .env               ← API keys here
│   └── requirements.txt
│
├── frontend/               ← React UI
│   ├── src/App.jsx        ← Main component
│   ├── src/index.css      ← Styles
│   └── package.json
│
└── Documentation
    ├── README.md              ← Full docs
    ├── QUICKSTART.md          ← 5-min setup
    ├── TESTING_GUIDE.md       ← How to test
    └── API_KEYS_SETUP.md      ← Key setup
```

---

## 🎓 Usage Flow

```
1. Click "Start Recording"
2. Speak into microphone
3. Click "Stop Recording"
   → See transcribed text

4. Select target language
5. Click "Translate"
   → See translation

6. Highlight text (or use all)
7. Click transformation button
   → See generated content
```

---

## 💰 Costs (Approximate)

| Action | Cost |
|--------|------|
| 1 minute transcription | $0.006 |
| 1 image | $0.04 |
| 1 audio (100 words) | $0.002 |
| 1 game/quiz/flashcard | $0.01-0.05 |
| Translation | Free |

**Typical session (10 min):** ~$0.50-$1.00

---

## 🔧 Customization Points

```javascript
// frontend/src/App.jsx

// Change WebSocket URL (line 5)
const WS_URL = 'ws://localhost:8000/ws'

// Change API URL (line 6)
const API_URL = 'http://localhost:8000/api'

// Add more languages (line 257+)
<option value="hi">Hindi</option>
```

```python
# backend/main.py

# Change port (line 341)
port=settings.port  # Edit in .env

# Add CORS origins (backend/.env)
CORS_ORIGINS=http://localhost:3000,http://yoursite.com
```

---

## 📚 Documentation

| Guide | Purpose |
|-------|---------|
| [README.md](README.md) | Complete overview |
| [QUICKSTART.md](QUICKSTART.md) | Get started in 5 min |
| [TESTING_GUIDE.md](TESTING_GUIDE.md) | How to test everything |
| [API_KEYS_SETUP.md](API_KEYS_SETUP.md) | Where to get/put keys |
| [S2_DEV_INTEGRATION.md](S2_DEV_INTEGRATION.md) | WebSocket setup |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Architecture details |
| [SYSTEM_DIAGRAM.md](SYSTEM_DIAGRAM.md) | Visual diagrams |

---

## ✅ Success Checklist

Before testing, verify:
- [ ] Node.js installed (`node --version`)
- [ ] Python installed (`python --version`)
- [ ] Ran setup script
- [ ] Added API keys to `backend/.env`
- [ ] Backend starts on port 8000
- [ ] Frontend starts on port 5173
- [ ] Browser shows "Connected" (green)
- [ ] Microphone permission granted

---

## 🆘 Emergency Reset

```bash
# Start fresh
cd c:\Users\Advay\Hackathon

# Delete virtual environment
rm -rf backend/venv

# Delete node modules
rm -rf frontend/node_modules

# Re-run setup
setup.bat  # or ./setup.sh
```

---

## 📞 Support

**Check these first:**
1. Terminal output messages
2. Browser console (F12)
3. `http://localhost:8000/health`
4. API docs at `/docs`

**Common fixes:**
- Restart backend/frontend
- Clear browser cache
- Check API keys in `.env`
- Verify ports 8000 & 5173 are free

---

## 🎉 You're Ready!

**Minimum to start:**
1. Run `setup.bat` or `setup.sh`
2. Add OpenAI key to `backend/.env`
3. Start backend & frontend
4. Open http://localhost:5173
5. Test recording → transcription

**That's it!** 🚀

See [TESTING_GUIDE.md](TESTING_GUIDE.md) for detailed testing.
