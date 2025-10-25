import React, { useState, useEffect, useRef } from 'react'

// Note: Replace this with your s2.dev WebSocket URL when available
const WS_URL = 'ws://localhost:8000/ws'
const API_URL = 'http://localhost:8000/api'

function App() {
  const [isConnected, setIsConnected] = useState(false)
  const [isRecording, setIsRecording] = useState(false)
  const [transcribedText, setTranscribedText] = useState('')
  const [selectedText, setSelectedText] = useState('')
  const [targetLanguage, setTargetLanguage] = useState('es')
  const [translatedText, setTranslatedText] = useState('')
  const [transformResult, setTransformResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const wsRef = useRef(null)
  const mediaRecorderRef = useRef(null)
  const audioChunksRef = useRef([])
  const clientIdRef = useRef(Math.random().toString(36).substring(7))

  // WebSocket connection
  useEffect(() => {
    connectWebSocket()
    return () => {
      if (wsRef.current) {
        wsRef.current.close()
      }
    }
  }, [])

  const connectWebSocket = () => {
    try {
      // Use s2.dev URL when available, fallback to local for now
      const ws = new WebSocket(`${WS_URL}/${clientIdRef.current}`)

      ws.onopen = () => {
        console.log('WebSocket connected')
        setIsConnected(true)
      }

      ws.onmessage = (event) => {
        const message = JSON.parse(event.data)
        console.log('Received message:', message)
        handleWebSocketMessage(message)
      }

      ws.onerror = (error) => {
        console.error('WebSocket error:', error)
        setIsConnected(false)
      }

      ws.onclose = () => {
        console.log('WebSocket disconnected')
        setIsConnected(false)
        // Attempt to reconnect after 3 seconds
        setTimeout(connectWebSocket, 3000)
      }

      wsRef.current = ws
    } catch (error) {
      console.error('Failed to connect WebSocket:', error)
    }
  }

  const handleWebSocketMessage = (message) => {
    switch (message.type) {
      case 'transcription_update':
        setTranscribedText(prev => {
          const newText = message.data?.text || ''
          return prev ? `${prev} ${newText}` : newText
        })
        break
      case 'translation_update':
        setTranslatedText(message.data?.translated_text || '')
        break
      case 'transformation_result':
        setTransformResult(message.data)
        setLoading(false)
        break
      case 'confirmation':
        console.log('Confirmed:', message.message)
        break
      case 'error':
        console.error('Server error:', message.error)
        setLoading(false)
        break
      default:
        console.log('Unknown message type:', message.type)
    }
  }

  const sendWebSocketMessage = (type, data) => {
    if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
      wsRef.current.send(JSON.stringify({ type, data }))
    }
  }

  // Recording functions
  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const mediaRecorder = new MediaRecorder(stream)

      mediaRecorderRef.current = mediaRecorder
      audioChunksRef.current = []

      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data)
      }

      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/wav' })
        await transcribeAudio(audioBlob)
        stream.getTracks().forEach(track => track.stop())
      }

      mediaRecorder.start()
      setIsRecording(true)
    } catch (error) {
      console.error('Error starting recording:', error)
      alert('Failed to access microphone')
    }
  }

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop()
      setIsRecording(false)
    }
  }

  const transcribeAudio = async (audioBlob) => {
    try {
      setLoading(true)
      const reader = new FileReader()

      reader.onloadend = async () => {
        const base64Audio = reader.result.split(',')[1]

        const response = await fetch(`${API_URL}/transcribe`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            audio_data: base64Audio,
            language: 'en'
          })
        })

        if (!response.ok) {
          const errorData = await response.json()
          throw new Error(errorData.detail || 'Transcription failed')
        }

        const data = await response.json()
        const newText = data?.text || ''

        setTranscribedText(prev => prev ? `${prev} ${newText}` : newText)

        // Notify via WebSocket
        sendWebSocketMessage('transcription', { text: newText })
        setLoading(false)
      }

      reader.readAsDataURL(audioBlob)
    } catch (error) {
      console.error('Transcription error:', error)
      alert(`Transcription error: ${error.message}`)
      setLoading(false)
    }
  }

  const handleTextSelection = () => {
    const selection = window.getSelection()
    const text = selection.toString().trim()
    if (text) {
      setSelectedText(text)
    }
  }

  const translateText = async () => {
    if (!transcribedText) return

    try {
      setLoading(true)
      const response = await fetch(`${API_URL}/translate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          text: transcribedText,
          source_language: 'auto',
          target_language: targetLanguage
        })
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Translation failed')
      }

      const data = await response.json()
      setTranslatedText(data?.translated_text || '')
      sendWebSocketMessage('translation', data)
      setLoading(false)
    } catch (error) {
      console.error('Translation error:', error)
      alert(`Translation error: ${error.message}`)
      setLoading(false)
    }
  }

  const transformContent = async (transformType) => {
    const textToTransform = selectedText || transcribedText
    if (!textToTransform) {
      alert('Please select text or record audio first')
      return
    }

    try {
      setLoading(true)
      setTransformResult(null)

      const response = await fetch(`${API_URL}/transform/${transformType}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          text: textToTransform,
          transform_type: transformType,
          language: 'en'
        })
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.detail || `${transformType} transformation failed`)
      }

      const data = await response.json()

      // Validate the response data
      if (!data) {
        throw new Error('No data returned from API')
      }

      setTransformResult({ type: transformType, data })

      sendWebSocketMessage('transformation', {
        transform_type: transformType,
        text: textToTransform
      })

      setLoading(false)
    } catch (error) {
      console.error('Transformation error:', error)
      alert(`Transformation error: ${error.message}`)
      setLoading(false)
    }
  }

  const renderTransformResult = () => {
    if (!transformResult) return null

    const { type, data } = transformResult

    switch (type) {
      case 'image':
        return (
          <div className="result-container">
            <h3>Generated Image</h3>
            {data?.image_url && <img src={data.image_url} alt="Generated" style={{ maxWidth: '100%' }} />}
            {!data?.image_url && <p>Image URL not available</p>}
            <p><strong>Prompt:</strong> {data?.prompt_used || 'N/A'}</p>
            <p><strong>Description:</strong> {data?.description || 'N/A'}</p>
          </div>
        )

      case 'audio':
        return (
          <div className="result-container">
            <h3>Generated Audio</h3>
            {data?.audio_data && (
              <audio controls src={`data:audio/mp3;base64,${data.audio_data}`} style={{ width: '100%' }} />
            )}
            {!data?.audio_data && <p>Audio data not available</p>}
            <p><strong>Format:</strong> {data?.format || 'mp3'}</p>
          </div>
        )

      case 'game':
        return (
          <div className="result-container">
            <h3>Interactive Game: {data?.game_data?.title || 'Untitled Game'}</h3>
            <p><strong>Type:</strong> {data?.game_type || 'N/A'}</p>
            <p><strong>Instructions:</strong> {data?.instructions || 'No instructions provided'}</p>
            {data?.game_data && (
              <pre style={{ background: '#f0f0f0', padding: '10px', borderRadius: '4px', overflow: 'auto' }}>
                {JSON.stringify(data.game_data, null, 2)}
              </pre>
            )}
          </div>
        )

      case 'flashcards':
        return (
          <div className="result-container">
            <h3>Flashcards ({data?.total_cards || 0} cards)</h3>
            {data?.cards && data.cards.length > 0 ? (
              data.cards.map((card, idx) => (
                <div key={idx} style={{ background: 'white', padding: '10px', margin: '10px 0', borderRadius: '4px', border: '1px solid #ddd' }}>
                  <strong>Front:</strong> {card?.front || 'N/A'}<br />
                  <strong>Back:</strong> {card?.back || 'N/A'}
                </div>
              ))
            ) : (
              <p>No flashcards generated</p>
            )}
          </div>
        )

      case 'quiz':
        return (
          <div className="result-container">
            <h3>Quiz ({data?.total_questions || 0} questions)</h3>
            {data?.questions && data.questions.length > 0 ? (
              data.questions.map((q, idx) => (
                <div key={idx} style={{ background: 'white', padding: '10px', margin: '10px 0', borderRadius: '4px', border: '1px solid #ddd' }}>
                  <p><strong>Q{idx + 1}:</strong> {q?.question || 'N/A'}</p>
                  {q?.options && q.options.length > 0 && (
                    <ul>
                      {q.options.map((opt, i) => (
                        <li key={i}>{opt}</li>
                      ))}
                    </ul>
                  )}
                  <p style={{ color: 'green' }}><strong>Answer:</strong> {q?.correct_answer || 'N/A'}</p>
                  {q?.explanation && (
                    <p style={{ color: '#666', fontSize: '0.9em' }}><em>{q.explanation}</em></p>
                  )}
                </div>
              ))
            ) : (
              <p>No quiz questions generated</p>
            )}
          </div>
        )

      default:
        return <div className="result-container">Result: {JSON.stringify(data)}</div>
    }
  }

  return (
    <div className="container">
      <div className={`connection-status ${isConnected ? 'connected' : 'disconnected'}`}>
        {isConnected ? 'Connected' : 'Disconnected'}
      </div>

      <div className="header">
        <h1>Educational Learning System</h1>
        <p>Voice-based learning with AI transformations</p>
      </div>

      <div className="main-content">
        <div className="panel">
          <h2>Voice Input</h2>
          <button
            className={`button ${isRecording ? 'recording' : ''}`}
            onClick={isRecording ? stopRecording : startRecording}
          >
            {isRecording ? 'Stop Recording' : 'Start Recording'}
          </button>

          <div className="text-display" onMouseUp={handleTextSelection}>
            {transcribedText || 'Your transcribed text will appear here...'}
          </div>

          {selectedText && (
            <div style={{ marginTop: '10px', padding: '10px', background: '#e8f5e9', borderRadius: '4px' }}>
              <strong>Selected:</strong> {selectedText}
            </div>
          )}
        </div>

        <div className="panel">
          <h2>Translation</h2>
          <select
            className="language-selector"
            value={targetLanguage}
            onChange={(e) => setTargetLanguage(e.target.value)}
          >
            <option value="es">Spanish</option>
            <option value="fr">French</option>
            <option value="de">German</option>
            <option value="it">Italian</option>
            <option value="pt">Portuguese</option>
            <option value="zh-CN">Chinese</option>
            <option value="ja">Japanese</option>
            <option value="ko">Korean</option>
          </select>

          <button className="button" onClick={translateText} disabled={!transcribedText || loading}>
            Translate
          </button>

          <div className="text-display">
            {translatedText || 'Translation will appear here...'}
          </div>
        </div>
      </div>

      <div className="panel">
        <h2>Transform to Learning Format</h2>
        <p>Select text above or use all transcribed text, then choose a transformation:</p>

        <div className="transform-buttons">
          <button className="button" onClick={() => transformContent('image')} disabled={loading}>
            Generate Image
          </button>
          <button className="button" onClick={() => transformContent('audio')} disabled={loading}>
            Generate Audio
          </button>
          <button className="button" onClick={() => transformContent('game')} disabled={loading}>
            Create Game
          </button>
          <button className="button" onClick={() => transformContent('flashcards')} disabled={loading}>
            Create Flashcards
          </button>
          <button className="button" onClick={() => transformContent('quiz')} disabled={loading}>
            Create Quiz
          </button>
        </div>

        {loading && <div className="loading">Processing...</div>}

        {renderTransformResult()}
      </div>
    </div>
  )
}

export default App
