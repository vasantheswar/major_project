"""
Test script for the new Gemini-powered personality prediction.
Tests INTP description and other personality types.
"""

import requests
import json

# Test cases for different personality types
test_cases = [
    {
        "name": "INTP - The Thinker",
        "text": """INTP – The Thinker

You are curious, analytical, and love exploring ideas. You prefer logic over emotions and enjoy understanding how systems and concepts work deeply.""",
        "expected": "INTP"
    },
    {
        "name": "ESFJ - The Consul",
        "text": """I absolutely love being around people and organizing social events! I make decisions based on how they'll affect others and always try to maintain harmony in my relationships. I'm very practical and detail-oriented, preferring established methods over experimental approaches.""",
        "expected": "ESFJ"
    },
    {
        "name": "ENFP - The Campaigner",
        "text": """I get so excited about new possibilities and love brainstorming creative ideas! I connect with people on an emotional level and care deeply about their wellbeing. I prefer to keep my options open rather than sticking to strict plans - you never know what amazing opportunities might come up!""",
        "expected": "ENFP"
    }
]

print("=" * 70)
print("GEMINI PERSONALITY PREDICTION TEST")
print("=" * 70)

url = "http://127.0.0.1:8081/predict"

for i, test_case in enumerate(test_cases, 1):
    print(f"\nTest {i}: {test_case['name']}")
    print(f"Expected Type: {test_case['expected']}")
    print("-" * 70)
    
    try:
        response = requests.post(url, json={"data": test_case["text"]})
        
        if response.status_code == 200:
            result = response.json()
            predicted_type = result.get("type", "Unknown")
            explanation = result.get("explanation", "No explanation")
            
            # Check if prediction matches expected
            match = "✅ CORRECT" if predicted_type == test_case["expected"] else "❌ INCORRECT"
            
            print(f"Predicted Type: {predicted_type} {match}")
            print(f"\nExplanation:")
            print(explanation)
        else:
            print(f"❌ Error: Status code {response.status_code}")
            print(response.text)
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
