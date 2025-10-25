"""
Live testing script for the Educational Learning System API.
This script tests the actual functionality with your API keys.

Run this after starting the backend to verify everything works.
"""

import requests
import json
import time

API_BASE = "http://localhost:8000/api"
HEALTH_URL = "http://localhost:8000/health"


def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def print_success(text):
    print(f"✓ {text}")


def print_error(text):
    print(f"✗ {text}")


def test_1_health_check():
    """Test 1: Health check and API key verification"""
    print_header("TEST 1: Health Check & API Keys")

    try:
        response = requests.get(HEALTH_URL)
        data = response.json()

        print(f"Status: {data['status']}")
        print(f"\nServices Running:")
        for service, status in data['services'].items():
            print(f"  - {service}: {'✓' if status else '✗'}")

        print(f"\nAPI Keys Configured:")
        for key, status in data['api_keys_configured'].items():
            print(f"  - {key}: {'✓' if status else '✗ MISSING'}")

        if not data['api_keys_configured']['openai']:
            print_error("OpenAI API key not configured! Add it to backend/.env")
            return False

        if not data['api_keys_configured']['anthropic']:
            print("\n⚠️  Anthropic API key not configured (optional - needed for games/quizzes)")

        print_success("Health check passed")
        return True

    except Exception as e:
        print_error(f"Health check failed: {e}")
        return False


def test_2_translation():
    """Test 2: Translation service"""
    print_header("TEST 2: Translation Service")

    try:
        test_text = "Hello, how are you today?"
        print(f"Original: {test_text}")

        response = requests.post(
            f"{API_BASE}/translate",
            json={
                "text": test_text,
                "source_language": "en",
                "target_language": "es"
            }
        )

        if response.status_code != 200:
            print_error(f"Translation failed: {response.text}")
            return False

        data = response.json()
        print(f"Spanish: {data['translated_text']}")

        if data['translated_text']:
            print_success("Translation works!")
            return True
        else:
            print_error("Translation returned empty result")
            return False

    except Exception as e:
        print_error(f"Translation test failed: {e}")
        return False


def test_3_text_to_audio():
    """Test 3: Text-to-speech (requires OpenAI key)"""
    print_header("TEST 3: Text-to-Speech (Audio Generation)")

    try:
        test_text = "The solar system has eight planets."
        print(f"Converting to audio: {test_text}")

        response = requests.post(
            f"{API_BASE}/transform/audio",
            json={
                "text": test_text,
                "transform_type": "audio",
                "language": "en"
            }
        )

        if response.status_code != 200:
            error_data = response.json()
            print_error(f"Audio generation failed: {error_data.get('detail', 'Unknown error')}")
            if "API key" in str(error_data):
                print("  → Check your OpenAI API key in backend/.env")
            return False

        data = response.json()

        if data.get('audio_data'):
            audio_length = len(data['audio_data'])
            print(f"Audio generated: {audio_length} bytes (base64)")
            print(f"Format: {data.get('format', 'unknown')}")
            print_success("Audio generation works!")
            return True
        else:
            print_error("No audio data in response")
            return False

    except Exception as e:
        print_error(f"Audio test failed: {e}")
        return False


def test_4_flashcards():
    """Test 4: Flashcard generation (requires Anthropic key)"""
    print_header("TEST 4: Flashcard Generation")

    try:
        test_text = "Photosynthesis is the process by which plants convert sunlight into energy."
        print(f"Creating flashcards from: {test_text}")

        response = requests.post(
            f"{API_BASE}/transform/flashcards",
            json={
                "text": test_text,
                "transform_type": "flashcard",
                "language": "en"
            }
        )

        if response.status_code != 200:
            error_data = response.json()
            print_error(f"Flashcard generation failed: {error_data.get('detail', 'Unknown error')}")
            if "API key" in str(error_data):
                print("  → Check your Anthropic API key in backend/.env")
            return False

        data = response.json()

        if data.get('cards') and len(data['cards']) > 0:
            print(f"Generated {data['total_cards']} flashcards:")
            for i, card in enumerate(data['cards'][:2]):  # Show first 2
                print(f"\n  Card {i+1}:")
                print(f"    Front: {card.get('front', 'N/A')}")
                print(f"    Back: {card.get('back', 'N/A')}")

            print_success("Flashcard generation works!")
            return True
        else:
            print_error("No flashcards generated")
            return False

    except Exception as e:
        print_error(f"Flashcard test failed: {e}")
        return False


def test_5_image_generation():
    """Test 5: Image generation (requires OpenAI key)"""
    print_header("TEST 5: Image Generation (DALL-E)")

    try:
        test_text = "A water cycle diagram showing evaporation, condensation, and precipitation"
        print(f"Generating image for: {test_text}")
        print("⏳ This may take 15-30 seconds...")

        response = requests.post(
            f"{API_BASE}/transform/image",
            json={
                "text": test_text,
                "transform_type": "image",
                "language": "en"
            },
            timeout=60  # Image generation can take a while
        )

        if response.status_code != 200:
            error_data = response.json()
            print_error(f"Image generation failed: {error_data.get('detail', 'Unknown error')}")
            if "API key" in str(error_data):
                print("  → Check your OpenAI API key in backend/.env")
            return False

        data = response.json()

        if data.get('image_url'):
            print(f"Image URL: {data['image_url'][:60]}...")
            print(f"Prompt used: {data.get('prompt_used', 'N/A')[:60]}...")
            print_success("Image generation works!")
            return True
        else:
            print_error("No image URL in response")
            return False

    except requests.Timeout:
        print_error("Image generation timed out (took too long)")
        return False
    except Exception as e:
        print_error(f"Image test failed: {e}")
        return False


def test_6_game_creation():
    """Test 6: Game creation (requires Anthropic key)"""
    print_header("TEST 6: Interactive Game Creation")

    try:
        test_text = "The planets in our solar system are Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune."
        print(f"Creating game from: {test_text}")

        response = requests.post(
            f"{API_BASE}/transform/game",
            json={
                "text": test_text,
                "transform_type": "game",
                "language": "en"
            }
        )

        if response.status_code != 200:
            error_data = response.json()
            print_error(f"Game creation failed: {error_data.get('detail', 'Unknown error')}")
            if "API key" in str(error_data):
                print("  → Check your Anthropic API key in backend/.env")
            return False

        data = response.json()

        if data.get('game_data'):
            print(f"Game type: {data.get('game_type', 'N/A')}")
            print(f"Instructions: {data.get('instructions', 'N/A')[:80]}...")
            game_data = data.get('game_data', {})
            print(f"Game title: {game_data.get('title', 'N/A')}")
            print_success("Game creation works!")
            return True
        else:
            print_error("No game data in response")
            return False

    except Exception as e:
        print_error(f"Game test failed: {e}")
        return False


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("  EDUCATIONAL LEARNING SYSTEM - LIVE API TESTS")
    print("="*60)
    print("\nMake sure the backend is running on http://localhost:8000")
    print("Press Ctrl+C to cancel, or wait 3 seconds to start...\n")

    try:
        time.sleep(3)
    except KeyboardInterrupt:
        print("\n\nTests cancelled by user\n")
        return

    results = {}

    # Run tests
    results["Health Check"] = test_1_health_check()

    # Only continue if health check passes
    if not results["Health Check"]:
        print("\n❌ Health check failed. Fix the issues above and try again.\n")
        return

    time.sleep(1)
    results["Translation"] = test_2_translation()

    time.sleep(1)
    results["Audio Generation"] = test_3_text_to_audio()

    time.sleep(1)
    results["Flashcards"] = test_4_flashcards()

    time.sleep(1)
    results["Image Generation"] = test_5_image_generation()

    time.sleep(1)
    results["Game Creation"] = test_6_game_creation()

    # Summary
    print_header("TEST SUMMARY")

    passed = sum(1 for v in results.values() if v)
    total = len(results)

    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name:.<40} {status}")

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Everything is working correctly!")
    elif passed >= total - 2:
        print(f"\n⚠️  Most tests passed ({passed}/{total})")
        print("Some features may require additional API keys.")
    else:
        print(f"\n❌ {total - passed} test(s) failed")
        print("\nCommon issues:")
        print("  1. Backend not running: Start with 'python main.py'")
        print("  2. API keys missing: Check backend/.env file")
        print("  3. Invalid API keys: Verify keys are correct and active")


if __name__ == "__main__":
    run_all_tests()
