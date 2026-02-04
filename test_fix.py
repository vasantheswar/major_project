"""
Quick test to verify the improved MBTI type extraction
"""
import requests

url = "http://localhost:8081/predict"
text = "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions."

print("Testing improved Mistral response parsing...")
print(f"URL: {url}")
print(f"Text: {text[:60]}...")
print()

try:
    response = requests.post(url, json={"data": text}, timeout=30)
    response.raise_for_status()
    result = response.json()
    
    predicted_type = result.get('type', 'N/A')
    print(f"Predicted Type: {predicted_type}")
    
    # Check if it's a valid MBTI type (4 letters)
    if len(predicted_type) == 4 and predicted_type[0] in 'EI' and predicted_type[1] in 'NS' and predicted_type[2] in 'TF' and predicted_type[3] in 'JP':
        print("✓ SUCCESS: Valid MBTI type!")
        print(f"  Energy: {predicted_type[0]} ({'Extroversion' if predicted_type[0]=='E' else 'Introversion'})")
        print(f"  Information: {predicted_type[1]} ({'Sensing' if predicted_type[1]=='S' else 'Intuition'})")
        print(f"  Decisions: {predicted_type[2]} ({'Thinking' if predicted_type[2]=='T' else 'Feeling'})")
        print(f"  Lifestyle: {predicted_type[3]} ({'Judging' if predicted_type[3]=='J' else 'Perceiving'})")
    else:
        print(f"✗ FAIL: Invalid type '{predicted_type}' - should be 4-letter MBTI code")
        
except Exception as e:
    print(f"Error: {e}")
