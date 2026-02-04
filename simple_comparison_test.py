"""
Simple test without emojis for better console compatibility
"""
import requests
import json

url = "http://localhost:8081/predict_with_mistral"

tests = [
    "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions.",
    "I get energized from being around people and love meeting new friends! I trust my gut feelings when making decisions.",
    "I enjoy analyzing systems and finding logical solutions to problems. I prefer objective data over subjective opinions.",
]

print("=" * 70)
print("PERSONALITY PREDICTION COMPARISON TEST")
print("=" * 70)

results = []
for i, text in enumerate(tests, 1):
    print(f"\n[Test {i}] Input: {text[:60]}...")
    
    try:
        response = requests.post(url, json={"data": text}, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        local = result.get('local_type', 'N/A')
        mistral = result.get('mistral_type', 'N/A')
        
        print(f"  Local:   {local}")
        print(f"  Mistral: {mistral}")
        print(f"  Match:   {'YES' if local == mistral else 'NO'}")
        
        results.append({
            'local': local,
            'mistral': mistral,
            'match': local == mistral
        })
        
    except Exception as e:
        print(f"  Error: {e}")
        results.append(None)

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

local_types = [r['local'] for r in results if r]
mistral_types = [r['mistral'] for r in results if r]
matches = [r['match'] for r in results if r]

print(f"Tests run: {len(results)}")
print(f"Local types:   {', '.join(local_types)}")
print(f"Mistral types: {', '.join(mistral_types)}")
print(f"Agreements: {sum(matches)}/{len(matches)}")

# Check for local model bias
unique_local = set(local_types)
if len(unique_local) == 1:
    print(f"\nWARNING: Local model always predicts {local_types[0]} - possible bias!")
else:
    print(f"\nLocal model variety: {len(unique_local)} different types")

print("=" * 70)
