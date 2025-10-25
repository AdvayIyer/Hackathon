# Testing Guide - How to Get Everything Running

## Step 1: Get Your API Keys

You'll need API keys from OpenAI and Anthropic. Here's exactly where to get them:

### OpenAI API Key (Required for: Transcription, Images, Audio)

1. **Go to**: https://platform.openai.com/api-keys
2. **Sign up/Login** to your OpenAI account
3. **Click**: "Create new secret key"
4. **Copy** the key (starts with `sk-...`)
5. **Important**: Save it somewhere - you can only see it once!

**Cost**: Pay-as-you-go
- Whisper (transcription): ~$0.006 per minute
- DALL-E (images): ~$0.04 per image
- TTS (audio): ~$0.015 per 1000 characters

### Anthropic API Key (Required for: Games, Flashcards, Quizzes)

1. **Go to**: https://console.anthropic.com/settings/keys
2. **Sign up/Login** to your Anthropic account
3. **Click**: "Create Key"
4. **Copy** the key (starts with `sk-ant-...`)
5. **Important**: Save it somewhere safe!

**Cost**: Pay-as-you-go
- Claude API: ~$0.003 per 1000 tokens (very affordable)

### Note on Free Trials
- OpenAI: New accounts get $5 free credit
- Anthropic: Contact them for trial credits

---

## Step 2: Install Everything

### Windows Users:

```bash
# Open Command Prompt or PowerShell
cd c:\Users\Advay\Hackathon

# Run the setup script
setup.bat
```

### Mac/Linux Users:

```bash
# Open Terminal
cd /path/to/Hackathon

# Make script executable
chmod +x setup.sh

# Run the setup script
./setup.sh
```

**What this does:**
- Creates Python virtual environment
- Installs all Python packages
- Installs all Node packages
- Creates `.env` file from template

---

## Step 3: Add Your API Keys

1. **Open** the file: `backend\.env`
2. **Find** these lines:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```

3. **Replace** with your actual keys:
   ```env
   OPENAI_API_KEY=sk-proj-abcd1234...your-actual-key
   ANTHROPIC_API_KEY=sk-ant-api03-xyz789...your-actual-key
   ```

4. **Save** the file

**Example of complete `.env` file:**
```env
# API Keys
OPENAI_API_KEY=sk-proj-abc123def456ghi789...
ANTHROPIC_API_KEY=sk-ant-api03-xyz789abc123...

# Server Configuration (leave these as-is)
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS (leave as-is for now)
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# S2.dev Configuration (optional - leave empty for now)
S2_DEV_URL=
```

---

## Step 4: Start the Backend

### Windows:

```bash
# Navigate to backend folder
cd backend

# Activate virtual environment
venv\Scripts\activate

# You should see (venv) in your prompt now

# Start the server
python main.py
```

### Mac/Linux:

```bash
# Navigate to backend folder
cd backend

# Activate virtual environment
source venv/bin/activate

# You should see (venv) in your prompt now

# Start the server
python main.py
```

### ✅ Success Indicators:

You should see output like this:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Keep this terminal window open!**

---

## Step 5: Test the Backend API

Open a **new terminal window** and run:

### Quick Health Check:

```bash
curl http://localhost:8000/health
```

**Expected response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00.123456",
  "services": {
    "transcription": true,
    "translation": true,
    "content_transform": true
  }
}
```

### Full API Test:

```bash
# Navigate to backend folder
cd backend

# Run test script
python test_api.py
```

**What you'll see:**
```
=== Testing Health Endpoint ===
Status: 200
✓ PASSED

=== Testing Translation ===
Original: Hello, how are you?
Translated: Hola, ¿cómo estás?
✓ PASSED

=== Testing Game Generation ===
Game Type: word_match
✓ PASSED

... and more tests
```

### View API Documentation:

Open your browser and go to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

You can test all endpoints directly from the browser!

---

## Step 6: Start the Frontend

Open **another new terminal window**:

```bash
# Navigate to frontend folder
cd frontend

# Start the development server
npm run dev
```

### ✅ Success Indicators:

You should see:
```
  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Keep this terminal window open too!**

---

## Step 7: Test the Full System

1. **Open your browser** to: http://localhost:5173

2. **Check connection status**:
   - Look at top-right corner
   - Should show green "Connected" badge
   - If red "Disconnected", check backend is running

3. **Test Voice Recording**:
   - Click "Start Recording" button
   - Allow microphone access when prompted
   - Speak clearly: "The water cycle includes evaporation, condensation, and precipitation"
   - Click "Stop Recording"
   - Wait 2-5 seconds
   - Your text should appear in the display area

4. **Test Translation**:
   - Select "Spanish" from the dropdown
   - Click "Translate" button
   - Wait ~1 second
   - Translation should appear on the right

5. **Test Transformations**:
   - Highlight some text (or use all of it)
   - Click "Generate Image"
   - Wait 10-20 seconds
   - An AI-generated educational image should appear

   Try other transformations:
   - "Generate Audio" - Creates narration (3-5 sec)
   - "Create Game" - Makes interactive game (3-8 sec)
   - "Create Flashcards" - Generates study cards (3-8 sec)
   - "Create Quiz" - Creates quiz questions (3-8 sec)

---

## Common Issues & Solutions

### ❌ "Module not found" errors

**Solution:**
```bash
cd backend
pip install -r requirements.txt
```

### ❌ "OpenAI API key not configured" error

**Solution:**
- Check `backend\.env` file exists
- Verify API key is correct (starts with `sk-proj-` or `sk-`)
- No quotes around the key
- No spaces before/after the key

### ❌ "Anthropic API key not configured" error

**Solution:**
- Check `backend\.env` file
- Verify API key starts with `sk-ant-`
- This only affects games/flashcards/quizzes
- Other features will still work

### ❌ Frontend shows "Disconnected"

**Solutions:**
1. Make sure backend is running on port 8000
2. Check terminal for backend errors
3. Try refreshing the browser page
4. Check browser console (F12) for errors

### ❌ Microphone not working

**Solutions:**
1. Grant microphone permissions in browser
2. Use Chrome or Firefox (best support)
3. Must use http://localhost (not IP address)
4. Check microphone works in other apps

### ❌ "Port 8000 already in use"

**Solution:**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

### ❌ API request fails with 401 Unauthorized

**Solution:**
- API key is invalid or expired
- Get a new key from OpenAI/Anthropic
- Check you copied the entire key

### ❌ "npm: command not found"

**Solution:**
- Install Node.js from https://nodejs.org/
- Restart terminal after installing
- Verify: `node --version` should work

---

## Verification Checklist

Use this to verify everything is working:

- [ ] Backend starts without errors
- [ ] `curl http://localhost:8000/health` returns healthy status
- [ ] API docs load at http://localhost:8000/docs
- [ ] Frontend loads at http://localhost:5173
- [ ] Connection status shows "Connected" (green)
- [ ] Can click "Start Recording" without errors
- [ ] Browser asks for microphone permission
- [ ] Recording shows transcribed text
- [ ] Translation works and shows Spanish text
- [ ] At least one transformation works (try "Create Flashcards" - fastest)

---

## Quick Test Without Recording

If you want to test transformations without recording:

1. **Open browser console** (F12)
2. **Paste this code**:
```javascript
// Simulate transcribed text
document.querySelector('.text-display').innerText = "The solar system has eight planets. The Sun is at the center.";
```
3. **Now test transformations** without needing to record

---

## API Key Testing

### Test OpenAI Key:

```bash
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer YOUR_OPENAI_KEY"
```

Should return a list of models.

### Test Anthropic Key:

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: YOUR_ANTHROPIC_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model":"claude-3-5-sonnet-20241022","max_tokens":10,"messages":[{"role":"user","content":"Hi"}]}'
```

Should return a response from Claude.

---

## Running Summary

**You need 3 terminal windows:**

1. **Terminal 1** - Backend:
   ```bash
   cd backend
   venv\Scripts\activate  # Windows
   python main.py
   ```

2. **Terminal 2** - Frontend:
   ```bash
   cd frontend
   npm run dev
   ```

3. **Terminal 3** - Testing (optional):
   ```bash
   cd backend
   python test_api.py
   ```

**And 1 browser window:**
- http://localhost:5173

---

## What Works Without API Keys

Without any API keys, you can still:
- ✅ Run the servers
- ✅ View the UI
- ✅ See the API documentation
- ❌ But transformations won't work (need the keys)

**Minimum to test**: Just the OpenAI key lets you test transcription, images, and audio.

---

## Next Steps After Testing

Once everything works:

1. **Customize the frontend** - Have your designer modify `frontend/src/App.jsx` and `frontend/src/index.css`

2. **Add s2.dev WebSocket** - See [S2_DEV_INTEGRATION.md](S2_DEV_INTEGRATION.md)

3. **Deploy to production** - See README.md deployment section

4. **Add features** - The code is well-documented and extensible

---

## Support

If you're still stuck:

1. Check the terminal outputs for error messages
2. Look at browser console (F12) for frontend errors
3. Review the logs carefully - they usually tell you what's wrong
4. Make sure you're in the right directory when running commands
5. Verify Node.js and Python are installed: `node --version` and `python --version`

**Everything working?** Great! You now have a fully functional educational learning system! 🎉
