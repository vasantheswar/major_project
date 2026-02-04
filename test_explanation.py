"""
Test the enhanced /predict endpoint with detailed explanation
"""
import requests

url = "http://localhost:8081/predict"
text = "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions. I enjoy planning things in advance."

print("Testing enhanced /predict endpoint with explanation...")
print(f"URL: {url}")
print(f"Text: {text[:70]}...")
print()

try:
    response = requests.post(url, json={"data": text}, timeout=30)
    response.raise_for_status()
    result = response.json()
    
    print("Response:")
    print(f"  Type: {result.get('type', 'N/A')}")
    print(f"  Explanation: {result.get('explanation', 'N/A')[:200]}...")
    print()
    
    if 'explanation' in result and len(result['explanation']) > 10:
        print("✓ SUCCESS: Explanation included!")
    else:
        print("✗ FAIL: No explanation in response")
        
except Exception as e:
    print(f"Error: {e}")
