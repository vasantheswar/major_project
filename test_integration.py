"""
Test script to verify both local model and Mistral integration
Run this after model retraining completes
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from predict_types import predict_type
from mistral_client import get_mistral_opinion

# Test samples
test_samples = [
    {
        "name": "Introverted Thinker",
        "text": "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions. I enjoy planning things in advance and like to have a clear structure to my day."
    },
    {
        "name": "Extroverted Feeler",
        "text": "I get energized from being around people and love meeting new friends! I trust my gut feelings when making decisions and I'm more interested in how things affect people emotionally. I prefer to keep my options open and be spontaneous."
    },
    {
        "name": "Analytical Type",
        "text": "I enjoy analyzing systems and finding logical solutions to problems. I prefer objective data over subjective opinions. I like to understand how things work at a fundamental level and I'm very detail-oriented."
    }
]

print("=" * 60)
print("PERSONALITY PREDICTION VERIFICATION TEST")
print("=" * 60)
print()

# Test local model
print("🤖 Testing Local Model")
print("-" * 60)
for sample in test_samples:
    prediction = predict_type(sample["text"])
    print(f"Sample: {sample['name']}")
    print(f"Prediction: {prediction}")
    print()

# Test Mistral integration
print("\n✨ Testing Mistral AI Integration")
print("-" * 60)
api_key = os.environ.get("MISTRAL_API_KEY")
if api_key:
    print("✓ API key found - will use Mistral Cloud API")
else:
    print("⚠ No API key - will attempt local Ollama")
print()

for sample in test_samples:
    result = get_mistral_opinion(sample["text"], api_key)
    print(f"Sample: {sample['name']}")
    print(f"Type: {result.get('type', 'Unknown')}")
    print(f"Explanation: {result.get('explanation', 'N/A')[:100]}...")
    print()

print("=" * 60)
print("Test complete!")
print("=" * 60)
