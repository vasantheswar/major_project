"""
Test the /predict_with_mistral endpoint directly
"""
import requests
import json

url = "http://localhost:8081/predict_with_mistral"
data = {
    "data": "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions. I enjoy planning things in advance and like to have a clear structure to my day."
}

print("Testing /predict_with_mistral endpoint...")
print(f"URL: {url}")
print(f"Input: {data['data'][:80]}...")
print()

try:
    response = requests.post(url, json=data, timeout=30)
    response.raise_for_status()
    result = response.json()
    
    print("=" * 60)
    print("COMPARISON RESULTS")
    print("=" * 60)
    print(f"\n🤖 Local Model: {result.get('local_type', 'N/A')}")
    print(f"✨ Mistral AI: {result.get('mistral_type', 'N/A')}")
    print(f"\n📝 Mistral's Explanation:")
    print(f"   {result.get('mistral_explanation', 'N/A')}")
    print("\n" + "=" * 60)
    
    if result.get('local_type') == result.get('mistral_type'):
        print("✅ BOTH MODELS AGREE!")
    else:
        print("⚠️ MODELS DISAGREE")
        
except Exception as e:
    print(f"❌ Error: {e}")
