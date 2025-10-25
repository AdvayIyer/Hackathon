# System Architecture Diagram

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERFACE                              │
│                      (React Frontend - Vite)                         │
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   Voice      │  │ Translation  │  │ Transform    │              │
│  │   Input      │  │  Interface   │  │  Controls    │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
│                                                                       │
│  ┌──────────────────────────────────────────────────────┐           │
│  │         Text Display & Selection Area                │           │
│  └──────────────────────────────────────────────────────┘           │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ HTTP REST API + WebSocket
                            │
┌───────────────────────────▼─────────────────────────────────────────┐
│                      BACKEND SERVER                                  │
│                   (Python FastAPI)                                   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                    API ENDPOINTS                             │   │
│  │  /api/transcribe  /api/translate  /api/transform/*          │   │
│  │  /ws/{client_id}  /health         /api/highlight/transform  │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                            │                                         │
│  ┌─────────────────────────┼─────────────────────────────────────┐ │
│  │           SERVICE LAYER │                                     │ │
│  │  ┌──────────────────┐   │   ┌──────────────────┐             │ │
│  │  │  Transcription   │   │   │   Translation    │             │ │
│  │  │    Service       │   │   │     Service      │             │ │
│  │  └──────────────────┘   │   └──────────────────┘             │ │
│  │                         │                                     │ │
│  │  ┌──────────────────────▼───────────────────┐                │ │
│  │  │   Content Transform Service             │                │ │
│  │  │  - Image Gen    - Audio Gen             │                │ │
│  │  │  - Game Gen     - Flashcard Gen         │                │ │
│  │  │  - Quiz Gen                             │                │ │
│  │  └──────────────────────┬───────────────────┘                │ │
│  │                         │                                     │ │
│  │  ┌──────────────────────▼───────────────────┐                │ │
│  │  │      WebSocket Manager                   │                │ │
│  │  │  - Connection Management                 │                │ │
│  │  │  - Session Storage                       │                │ │
│  │  │  - Real-time Updates                     │                │ │
│  │  └──────────────────────────────────────────┘                │ │
│  └───────────────────────────────────────────────────────────────┘ │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            │ API Calls
                            │
┌───────────────────────────▼─────────────────────────────────────────┐
│                    EXTERNAL AI SERVICES                              │
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   OpenAI     │  │  Anthropic   │  │   Google     │              │
│  │              │  │              │  │              │              │
│  │  - Whisper   │  │  - Claude    │  │  - Translate │              │
│  │  - DALL-E    │  │    (Games,   │  │  - Speech    │              │
│  │  - TTS       │  │     Quiz,    │  │    Recog.    │              │
│  │              │  │     Cards)   │  │              │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

### 1. Voice Recording → Transcription

```
User                Frontend             Backend              OpenAI
 │                     │                    │                   │
 │ Click Record        │                    │                   │
 ├────────────────────>│                    │                   │
 │                     │                    │                   │
 │ Speak...            │                    │                   │
 │────────────────────>│ Capture Audio      │                   │
 │                     │                    │                   │
 │ Click Stop          │                    │                   │
 ├────────────────────>│                    │                   │
 │                     │ Convert to Base64  │                   │
 │                     │                    │                   │
 │                     │ POST /transcribe   │                   │
 │                     ├───────────────────>│                   │
 │                     │                    │ Whisper API       │
 │                     │                    ├──────────────────>│
 │                     │                    │                   │
 │                     │                    │ Transcribed Text  │
 │                     │                    │<──────────────────┤
 │                     │   Response         │                   │
 │                     │<───────────────────┤                   │
 │                     │                    │                   │
 │   Display Text      │                    │                   │
 │<────────────────────┤                    │                   │
```

### 2. Translation Flow

```
User                Frontend             Backend              Google
 │                     │                    │                   │
 │ Select Language     │                    │                   │
 ├────────────────────>│                    │                   │
 │                     │                    │                   │
 │ Click Translate     │                    │                   │
 ├────────────────────>│                    │                   │
 │                     │ POST /translate    │                   │
 │                     ├───────────────────>│                   │
 │                     │                    │ Translate API     │
 │                     │                    ├──────────────────>│
 │                     │                    │                   │
 │                     │                    │ Translated Text   │
 │                     │                    │<──────────────────┤
 │                     │   Response         │                   │
 │                     │<───────────────────┤                   │
 │                     │                    │                   │
 │ Display Translation │                    │                   │
 │<────────────────────┤                    │                   │
```

### 3. Content Transformation Flow

```
User                Frontend             Backend              AI Service
 │                     │                    │                   │
 │ Highlight Text      │                    │                   │
 ├────────────────────>│ Store Selection    │                   │
 │                     │                    │                   │
 │ Click Transform     │                    │                   │
 │  (e.g., Image)      │                    │                   │
 ├────────────────────>│                    │                   │
 │                     │ POST /transform/   │                   │
 │                     │      image         │                   │
 │                     ├───────────────────>│                   │
 │                     │                    │ Generate Prompt   │
 │                     │                    │                   │
 │                     │                    │ DALL-E API        │
 │                     │                    ├──────────────────>│
 │                     │                    │                   │
 │                     │                    │ Generated Image   │
 │                     │                    │<──────────────────┤
 │                     │   Image URL        │                   │
 │                     │<───────────────────┤                   │
 │                     │                    │                   │
 │ Display Image       │                    │                   │
 │<────────────────────┤                    │                   │
```

### 4. WebSocket Real-Time Communication

```
Frontend            WebSocket Server        Backend Services
   │                      │                        │
   │ Connect              │                        │
   ├─────────────────────>│                        │
   │                      │ Register Client        │
   │                      ├───────────────────────>│
   │                      │                        │
   │ Connected ✓          │                        │
   │<─────────────────────┤                        │
   │                      │                        │
   │ Send Message         │                        │
   ├─────────────────────>│                        │
   │                      │ Process Message        │
   │                      ├───────────────────────>│
   │                      │                        │
   │                      │ Broadcast Update       │
   │                      │<───────────────────────┤
   │ Receive Update       │                        │
   │<─────────────────────┤                        │
   │                      │                        │
   │ Update UI            │                        │
   │                      │                        │
```

## Component Interaction Map

```
┌────────────────────────────────────────────────────────────┐
│                      FRONTEND                               │
│                                                              │
│  App.jsx                                                    │
│    │                                                         │
│    ├─── State Management                                    │
│    │      - transcribedText                                 │
│    │      - selectedText                                    │
│    │      - translatedText                                  │
│    │      - transformResult                                 │
│    │      - isConnected                                     │
│    │                                                         │
│    ├─── Audio Recording                                     │
│    │      - MediaRecorder API                               │
│    │      - startRecording()                                │
│    │      - stopRecording()                                 │
│    │                                                         │
│    ├─── API Communication                                   │
│    │      - fetch() for REST                                │
│    │      - WebSocket for real-time                         │
│    │                                                         │
│    └─── UI Rendering                                        │
│           - Voice controls                                  │
│           - Text display                                    │
│           - Transform buttons                               │
│           - Result rendering                                │
└────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌────────────────────────────────────────────────────────────┐
│                       BACKEND                               │
│                                                              │
│  main.py (FastAPI App)                                      │
│    │                                                         │
│    ├─── Middleware                                          │
│    │      - CORS                                            │
│    │      - Error handling                                  │
│    │                                                         │
│    ├─── Endpoints (15)                                      │
│    │      │                                                  │
│    │      ├─ /api/transcribe ────────> TranscriptionService │
│    │      │                                   │              │
│    │      ├─ /api/translate ─────────> TranslationService   │
│    │      │                                   │              │
│    │      ├─ /api/transform/* ───────> ContentTransform     │
│    │      │                              Service            │
│    │      │                                                  │
│    │      └─ /ws/{client_id} ─────────> WebSocketManager    │
│    │                                                         │
│    └─── Models (Pydantic)                                   │
│           - Request validation                              │
│           - Response serialization                          │
└────────────────────────────────────────────────────────────┘
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        PRODUCTION                            │
│                                                               │
│  ┌────────────┐                                              │
│  │   Users    │                                              │
│  └─────┬──────┘                                              │
│        │                                                      │
│        ▼                                                      │
│  ┌────────────┐                                              │
│  │    CDN     │ (Static Assets)                              │
│  └─────┬──────┘                                              │
│        │                                                      │
│        ▼                                                      │
│  ┌────────────┐                                              │
│  │   Nginx    │ (Reverse Proxy)                              │
│  └─────┬──────┘                                              │
│        │                                                      │
│        ├──────────────────┬──────────────┐                   │
│        ▼                  ▼              ▼                   │
│  ┌────────────┐    ┌────────────┐  ┌──────────┐             │
│  │  Frontend  │    │   Backend  │  │  s2.dev  │             │
│  │  (Static)  │    │  (FastAPI) │  │WebSocket │             │
│  └────────────┘    └─────┬──────┘  └──────────┘             │
│                          │                                    │
│                          ▼                                    │
│                    ┌────────────┐                            │
│                    │  Database  │                            │
│                    │ (Optional) │                            │
│                    └────────────┘                            │
│                          │                                    │
│                          ▼                                    │
│                    ┌────────────┐                            │
│                    │    Cache   │                            │
│                    │   (Redis)  │                            │
│                    └────────────┘                            │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │   External Services   │
              │  - OpenAI API         │
              │  - Anthropic API      │
              │  - Google APIs        │
              └───────────────────────┘
```

## Request Flow Timeline

```
T+0ms      User clicks "Start Recording"
           │
T+100ms    Browser requests microphone permission
           │
T+500ms    Recording starts
           │
T+5000ms   User speaks: "The water cycle..."
           │
T+7000ms   User clicks "Stop Recording"
           │
T+7010ms   Convert audio to base64
           │
T+7020ms   POST /api/transcribe
           │
T+7050ms   Backend receives request
           │
T+7060ms   OpenAI Whisper API call
           │
T+9000ms   Whisper returns transcription
           │
T+9010ms   Backend sends response
           │
T+9020ms   Frontend displays text
           │
T+10000ms  User selects language (Spanish)
           │
T+10200ms  User clicks "Translate"
           │
T+10210ms  POST /api/translate
           │
T+10300ms  Google Translate API call
           │
T+10800ms  Translation complete
           │
T+10810ms  Display translation
           │
T+12000ms  User highlights "water cycle"
           │
T+12500ms  User clicks "Generate Image"
           │
T+12510ms  POST /api/transform/image
           │
T+12600ms  Backend creates prompt
           │
T+12700ms  DALL-E API call
           │
T+27000ms  Image generation complete
           │
T+27010ms  Display image to user
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────────┐
│              PRESENTATION LAYER                  │
│  React 18 · JSX · CSS · HTML5                   │
└─────────────────────────────────────────────────┘
                      ▲
                      │
┌─────────────────────────────────────────────────┐
│              APPLICATION LAYER                   │
│  FastAPI · Pydantic · Python 3.8+               │
└─────────────────────────────────────────────────┘
                      ▲
                      │
┌─────────────────────────────────────────────────┐
│               SERVICE LAYER                      │
│  OpenAI · Anthropic · Google                    │
│  WebSockets · HTTP/REST                         │
└─────────────────────────────────────────────────┘
                      ▲
                      │
┌─────────────────────────────────────────────────┐
│              INFRASTRUCTURE LAYER                │
│  Uvicorn · Vite · Node.js · Python venv         │
└─────────────────────────────────────────────────┘
```

---

This diagram provides a complete visual overview of the system architecture, data flows, component interactions, and deployment structure.
