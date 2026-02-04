"""
Quick test of Mistral API connection
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('server/.env')

from server.mistral_client import get_mistral_opinion

api_key = os.environ.get("MISTRAL_API_KEY")
print(f"API Key loaded: {api_key[:10]}..." if api_key else "No API key found")
print()

test_text = "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions."

print("Testing Mistral AI connection...")
print(f"Input: {test_text[:80]}...")
print()

result = get_mistral_opinion(test_text, api_key)

print("Result:")
print(f"  Type: {result.get('type', 'Unknown')}")
print(f"  Explanation: {result.get('explanation', 'N/A')}")
print()
print("✅ Mistral integration is working!" if result.get('type') != 'Unknown' else "❌ Connection failed")
