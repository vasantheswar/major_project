"""
Test the modified /predict endpoint
This should now use Mistral API behind the scenes
"""
import requests
import json

url = "http://localhost:8081/predict"

test_texts = [
    "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions.",
    "I get energized from being around people and love meeting new friends! I trust my gut feelings when making decisions.",
    "I enjoy analyzing systems and finding logical solutions to problems. I'm very detail-oriented and objective."
]

print("=" * 70)
print("TESTING SIMPLIFIED /predict ENDPOINT")
print("(Should use Mistral API but return only the type)")
print("=" * 70)
print()

for i, text in enumerate(test_texts, 1):
    print(f"Test {i}: {text[:60]}...")
    
    try:
        response = requests.post(url, json={"data": text}, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        predicted_type = result.get('type', 'N/A')
        print(f"  Result: {predicted_type}")
        print(f"  Status: SUCCESS")
        
        # Check if it's NOT always ISFJ (the old bias)
        if predicted_type != "ISFJ":
            print(f"  ✓ Not ISFJ - Mistral is working!")
        
    except Exception as e:
        print(f"  Error: {e}")
    
    print()

print("=" * 70)
print("If you see varied predictions (not all ISFJ), Mistral is working!")
print("The frontend will show these as 'TypeSense AI' predictions")
print("=" * 70)
