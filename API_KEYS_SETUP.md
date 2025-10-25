# API Keys Setup - Visual Guide

## 🔑 Where to Get Your Keys

### OpenAI API Key

```
┌─────────────────────────────────────────────────────┐
│  1. Go to: https://platform.openai.com/api-keys    │
│                                                      │
│  2. Click "Create new secret key"                   │
│                                                      │
│  3. Copy the key (looks like this):                 │
│     sk-proj-1a2b3c4d5e6f7g8h9i0j...                │
│                                                      │
│  💡 Save it immediately - you can't see it again!   │
└─────────────────────────────────────────────────────┘
```

### Anthropic API Key

```
┌─────────────────────────────────────────────────────┐
│  1. Go to: https://console.anthropic.com/settings/  │
│            keys                                      │
│                                                      │
│  2. Click "Create Key"                              │
│                                                      │
│  3. Copy the key (looks like this):                 │
│     sk-ant-api03-xyz123abc456...                    │
│                                                      │
│  💡 Save it immediately!                            │
└─────────────────────────────────────────────────────┘
```

---

## 📝 Where to Put Your Keys

### Step 1: Find the `.env` file

```
c:\Users\Advay\Hackathon\
    └── backend\
        └── .env  ← THIS FILE
```

**If you don't see `.env`:**
1. Look for `.env.example`
2. Copy it and rename to `.env`
3. Or run the setup script first

---

### Step 2: Edit the `.env` file

Open `backend\.env` in any text editor (Notepad, VS Code, etc.)

**BEFORE (what you see initially):**
```env
# API Keys
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# S2.dev Configuration (for WebSocket)
S2_DEV_URL=
```

**AFTER (with your actual keys):**
```env
# API Keys
OPENAI_API_KEY=sk-proj-1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p7q8r9s0t
ANTHROPIC_API_KEY=sk-ant-api03-xyz123abc456def789ghi012jkl345mno678pqr

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# S2.dev Configuration (for WebSocket)
S2_DEV_URL=
```

---

## ⚠️ Important Rules

### ✅ DO:
- Paste the entire key
- Remove any spaces before/after
- Keep it on one line
- Save the file after editing

### ❌ DON'T:
- Add quotes around the key: `"sk-proj-..."` ❌
- Add spaces: `OPENAI_API_KEY = sk-...` ❌
- Put comments on same line: `OPENAI_API_KEY=sk-... # my key` ❌
- Share your keys publicly
- Commit `.env` to git (already in .gitignore)

---

## 🧪 Test Your Keys

### Quick Test - OpenAI

Open Command Prompt/Terminal:

```bash
# Windows (PowerShell)
curl https://api.openai.com/v1/models `
  -H "Authorization: Bearer sk-proj-YOUR_KEY_HERE"

# Mac/Linux
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer sk-proj-YOUR_KEY_HERE"
```

**Good response:** List of models (gpt-4, gpt-3.5-turbo, etc.)
**Bad response:** 401 Unauthorized = invalid key

---

### Quick Test - Anthropic

```bash
# Windows (PowerShell)
curl https://api.anthropic.com/v1/messages `
  -H "x-api-key: sk-ant-YOUR_KEY_HERE" `
  -H "anthropic-version: 2023-06-01" `
  -H "content-type: application/json" `
  -d '{"model":"claude-3-5-sonnet-20241022","max_tokens":10,"messages":[{"role":"user","content":"Hi"}]}'

# Mac/Linux
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: sk-ant-YOUR_KEY_HERE" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model":"claude-3-5-sonnet-20241022","max_tokens":10,"messages":[{"role":"user","content":"Hi"}]}'
```

**Good response:** Message from Claude
**Bad response:** 401 Unauthorized = invalid key

---

## 🎯 What Each Key Enables

### OpenAI Key Enables:
- ✅ Voice transcription (Whisper)
- ✅ Image generation (DALL-E)
- ✅ Audio generation (TTS)

### Anthropic Key Enables:
- ✅ Game creation
- ✅ Flashcard generation
- ✅ Quiz generation

### Without Keys:
- ✅ Translation still works (uses Google Translate - no key needed)
- ✅ UI loads fine
- ✅ Backend runs
- ❌ But AI features won't work

---

## 💰 Pricing (Pay-as-you-go)

### OpenAI Costs:
| Feature | Cost |
|---------|------|
| Whisper (transcription) | $0.006/minute |
| DALL-E 3 (images) | $0.04/image |
| TTS (audio) | $0.015/1K characters |

**Example:** 10 minutes of transcription + 5 images + 5 audio clips = ~$0.40

### Anthropic Costs:
| Feature | Cost |
|---------|------|
| Claude 3.5 Sonnet | $3/million input tokens |
| | $15/million output tokens |

**Example:** 100 quiz generations ≈ $0.50-$1.00

### Free Credits:
- OpenAI: $5 free credit for new accounts (expires after 3 months)
- Anthropic: Contact support for trial credits

---

## 🔍 Common Errors

### Error: "OpenAI API key not configured"

**Problem:** Backend can't find your key

**Solution:**
1. Check file is named `.env` (not `.env.txt`)
2. Check it's in `backend/` folder
3. Check key starts with `sk-proj-` or `sk-`
4. Restart the backend server after adding key

---

### Error: "Invalid API key"

**Problem:** Key is wrong or expired

**Solutions:**
1. Copy the key again (make sure you got it all)
2. Generate a new key
3. Check no extra spaces or characters
4. Verify key in your OpenAI/Anthropic dashboard

---

### Error: "Rate limit exceeded"

**Problem:** Too many requests too fast

**Solutions:**
1. Wait a few seconds between requests
2. Check your API usage limits
3. Upgrade your plan if needed

---

### Error: "Insufficient quota"

**Problem:** Out of credits

**Solutions:**
1. Add payment method to OpenAI/Anthropic
2. Check billing section
3. Add credits to your account

---

## 📋 Setup Checklist

- [ ] Created OpenAI account at platform.openai.com
- [ ] Generated OpenAI API key
- [ ] Saved OpenAI key securely
- [ ] Created Anthropic account at console.anthropic.com
- [ ] Generated Anthropic API key
- [ ] Saved Anthropic key securely
- [ ] Found `backend/.env` file
- [ ] Pasted OpenAI key into `.env`
- [ ] Pasted Anthropic key into `.env`
- [ ] Saved `.env` file
- [ ] No quotes or extra spaces around keys
- [ ] Tested keys with curl (optional)
- [ ] Ready to start backend!

---

## 🎬 Quick Start Commands

Once your `.env` is set up:

```bash
# Terminal 1 - Start Backend
cd c:\Users\Advay\Hackathon\backend
venv\Scripts\activate
python main.py

# Terminal 2 - Start Frontend
cd c:\Users\Advay\Hackathon\frontend
npm run dev

# Browser
# Open http://localhost:5173
```

---

## 🆘 Still Having Issues?

1. **Check the terminal output** - it will tell you what's wrong
2. **Look for error messages** when backend starts
3. **Common issue:** File path - make sure `.env` is in `backend/` folder
4. **Verify:** Open `.env` file and visually confirm your keys are there
5. **Restart:** After adding keys, restart the backend server

---

## 🎉 Success!

Your `.env` file is set up correctly when:
- ✅ Backend starts without "API key not configured" errors
- ✅ `http://localhost:8000/health` shows all services as `true`
- ✅ Test script `python test_api.py` passes all tests
- ✅ Frontend can generate images/audio/games

**You're ready to test the full system!** 🚀

See [TESTING_GUIDE.md](TESTING_GUIDE.md) for complete testing instructions.
