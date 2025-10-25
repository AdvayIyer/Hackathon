"""
Test script for the Educational Learning System API.
Run this after starting the backend to verify all endpoints are working.

Usage:
    python test_api.py
"""

import requests
import json
import base64
import time

# API Configuration
API_BASE_URL = "http://localhost:8000/api"
HEALTH_URL = "http://localhost:8000/health"


def test_health():
    """Test health endpoint"""
    print("\n=== Testing Health Endpoint ===")
    try:
        response = requests.get(HEALTH_URL)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False


def test_translation():
    """Test translation endpoint"""
    print("\n=== Testing Translation ===")
    try:
        data = {
            "text": "Hello, how are you?",
            "source_language": "en",
            "target_language": "es"
        }

        response = requests.post(f"{API_BASE_URL}/translate", json=data)
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Original: {result['original_text']}")
            print(f"Translated: {result['translated_text']}")
            print(f"From {result['source_language']} to {result['target_language']}")
            return True
        else:
            print(f"Error: {response.text}")
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def test_supported_languages():
    """Test supported languages endpoint"""
    print("\n=== Testing Supported Languages ===")
    try:
        response = requests.get(f"{API_BASE_URL}/languages")
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            languages = result.get('languages', {})
            print(f"Total languages supported: {len(languages)}")
            print(f"Sample languages: {list(languages.items())[:5]}")
            return True
        else:
            print(f"Error: {response.text}")
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def test_game_generation():
    """Test game generation (requires Anthropic API key)"""
    print("\n=== Testing Game Generation ===")
    try:
        data = {
            "text": "The solar system has eight planets: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune.",
            "transform_type": "game",
            "language": "en"
        }

        response = requests.post(f"{API_BASE_URL}/transform/game", json=data)
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Game Type: {result['game_type']}")
            print(f"Instructions: {result['instructions']}")
            print(f"Game Data: {json.dumps(result['game_data'], indent=2)[:200]}...")
            return True
        else:
            print(f"Error: {response.text}")
            if "API key not configured" in response.text:
                print("Note: This requires ANTHROPIC_API_KEY in .env")
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def test_flashcards_generation():
    """Test flashcards generation (requires Anthropic API key)"""
    print("\n=== Testing Flashcard Generation ===")
    try:
        data = {
            "text": "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce oxygen and energy in the form of sugar.",
            "transform_type": "flashcard",
            "language": "en"
        }

        response = requests.post(f"{API_BASE_URL}/transform/flashcards", json=data)
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Total Cards: {result['total_cards']}")
            if result['cards']:
                print(f"\nSample Card:")
                print(f"  Front: {result['cards'][0]['front']}")
                print(f"  Back: {result['cards'][0]['back']}")
            return True
        else:
            print(f"Error: {response.text}")
            if "API key not configured" in response.text:
                print("Note: This requires ANTHROPIC_API_KEY in .env")
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def test_quiz_generation():
    """Test quiz generation (requires Anthropic API key)"""
    print("\n=== Testing Quiz Generation ===")
    try:
        data = {
            "text": "The French Revolution began in 1789 and led to major changes in French society, including the end of absolute monarchy.",
            "transform_type": "quiz",
            "language": "en"
        }

        response = requests.post(f"{API_BASE_URL}/transform/quiz", json=data)
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Total Questions: {result['total_questions']}")
            if result['questions']:
                print(f"\nSample Question:")
                q = result['questions'][0]
                print(f"  Q: {q['question']}")
                print(f"  Type: {q['type']}")
                if 'options' in q:
                    print(f"  Options: {q['options']}")
                print(f"  Answer: {q['correct_answer']}")
            return True
        else:
            print(f"Error: {response.text}")
            if "API key not configured" in response.text:
                print("Note: This requires ANTHROPIC_API_KEY in .env")
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def test_websocket_stats():
    """Test WebSocket stats endpoint"""
    print("\n=== Testing WebSocket Stats ===")
    try:
        response = requests.get("http://localhost:8000/ws/stats")
        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Active Connections: {result['active_connections']}")
            print(f"Timestamp: {result['timestamp']}")
            return True
        else:
            print(f"Error: {response.text}")
            return False

    except Exception as e:
        print(f"Error: {e}")
        return False


def run_all_tests():
    """Run all API tests"""
    print("=" * 60)
    print("Educational Learning System API Tests")
    print("=" * 60)

    results = {
        "Health Check": test_health(),
        "Translation": test_translation(),
        "Supported Languages": test_supported_languages(),
        "Game Generation": test_game_generation(),
        "Flashcard Generation": test_flashcards_generation(),
        "Quiz Generation": test_quiz_generation(),
        "WebSocket Stats": test_websocket_stats(),
    }

    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)

    passed = sum(1 for v in results.values() if v)
    total = len(results)

    for test_name, result in results.items():
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{test_name:.<40} {status}")

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        print("\nNote: Some tests require API keys to be configured in .env:")
        print("  - Image/Audio/Transcription tests require OPENAI_API_KEY")
        print("  - Game/Flashcard/Quiz tests require ANTHROPIC_API_KEY")


if __name__ == "__main__":
    print("\nMake sure the backend is running on http://localhost:8000")
    print("Press Ctrl+C to cancel, or wait 3 seconds to continue...\n")

    try:
        time.sleep(3)
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\nTests cancelled by user")
