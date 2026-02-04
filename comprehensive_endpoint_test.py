"""
Comprehensive test of /predict_with_mistral endpoint with multiple samples
"""
import requests
import json

url = "http://localhost:8081/predict_with_mistral"

# Test samples representing different personality types
test_samples = [
    {
        "name": "Introverted Thinker (INTJ/ISTP)",
        "text": "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic and data rather than emotions. I enjoy planning things in advance and like to have a clear structure to my day."
    },
    {
        "name": "Extroverted Feeler (ENFP/ESFJ)",
        "text": "I get energized from being around people and love meeting new friends! I trust my gut feelings when making decisions and I'm more interested in how things affect people emotionally. I prefer to keep my options open and be spontaneous."
    },
    {
        "name": "Analytical Type (INTJ/INTP)",
        "text": "I enjoy analyzing systems and finding logical solutions to problems. I prefer objective data over subjective opinions. I like to understand how things work at a fundamental level and I'm very detail-oriented."
    },
    {
        "name": "Social Spontaneous (ESFP/ENFP)",
        "text": "I love being the life of the party and trying new experiences! I make decisions based on what feels right in the moment. I'm great at reading people's emotions and connecting with them on a personal level."
    }
]

print("=" * 80)
print("COMPREHENSIVE PERSONALITY PREDICTION COMPARISON TEST")
print("=" * 80)
print()

for i, sample in enumerate(test_samples, 1):
    print(f"\n[Sample {i}/{len(test_samples)}] {sample['name']}")
    print(f"Input: {sample['text'][:80]}...")
    print()
    
    try:
        response = requests.post(url, json={"data": sample["text"]}, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        local = result.get('local_type', 'N/A')
        mistral = result.get('mistral_type', 'N/A')
        explanation = result.get('mistral_explanation', 'N/A')
        
        print(f"  Local Model:  {local}")
        print(f"  Mistral AI:   {mistral}")
        
        if local == mistral:
            print("  ✅ MATCH")
        else:
            print("  ⚠️  DIFFER")
        
        print(f"\n  Mistral's Reasoning:")
        print(f"  {explanation[:150]}...")
        print("-" * 80)
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        print("-" * 80)

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print("✅ Test complete! Review the results above to verify:")
print("  1. Both models are returning predictions")
print("  2. Mistral provides explanations")
print("  3. Local model shows variety (not always the same type)")
print("=" * 80)
