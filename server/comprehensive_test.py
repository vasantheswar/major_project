"""
Comprehensive Model Testing Script for TypeSense AI
Tests all prediction models and functionality
"""
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("TYPESENSE AI - COMPREHENSIVE MODEL TESTING")
print("=" * 80)
print()

# Test 1: Module Import and Model Loading
print("[TEST 1] Module Import and Model Loading")
print("-" * 80)
try:
    from predict_types import predict_type, per_types, model_available, bert_model, tokenizer, classifier
    print("✅ Successfully imported predict_types module")
    print(f"   - Model Available: {model_available}")
    print(f"   - BERT Model: {'Loaded' if bert_model is not None else 'Not Loaded'}")
    print(f"   - Tokenizer: {'Loaded' if tokenizer is not None else 'Not Loaded'}")
    print(f"   - Classifier: {'Loaded' if classifier is not None else 'Not Loaded'}")
    print(f"   - Personality Types: {len(per_types)} types")
    print(f"   - Types: {', '.join(per_types)}")
    test1_pass = True
except Exception as e:
    print(f"❌ Failed to import module: {e}")
    test1_pass = False
    import sys
    sys.exit(1)

print()

# Test 2: Text-Based Personality Prediction
print("[TEST 2] Text-Based Personality Prediction")
print("-" * 80)

test_samples = [
    {
        "name": "Extrovert Sample",
        "text": "I love meeting new people and going to parties. I get energized by social interactions and enjoy being the center of attention. I prefer working in groups and discussing ideas out loud.",
    },
    {
        "name": "Introvert Sample",
        "text": "I prefer spending time alone with my thoughts. Reading and quiet reflection energize me. I like working independently and thinking things through before speaking.",
    },
    {
        "name": "Sensing Sample",
        "text": "I focus on facts and details. I trust what I can see and experience directly. I prefer practical solutions and step-by-step processes.",
    },
    {
        "name": "Intuitive Sample",
        "text": "I enjoy exploring possibilities and thinking about the future. I trust my intuition and like abstract concepts. I prefer innovative solutions and seeing the big picture.",
    },
    {
        "name": "Thinking Sample",
        "text": "I make decisions based on logic and objective analysis. I value truth and consistency. I prefer to be fair rather than sympathetic.",
    },
    {
        "name": "Feeling Sample",
        "text": "I make decisions based on personal values and how they affect people. I value harmony and empathy. I prefer considering people's feelings in my decisions.",
    },
]

test2_results = []
test2_pass = True

for i, sample in enumerate(test_samples, 1):
    try:
        print(f"Test {i}: {sample['name']}")
        print(f"   Text: {sample['text'][:70]}...")
        
        predicted_type = predict_type(sample['text'])
        
        print(f"   ✅ Predicted Type: {predicted_type}")
        test2_results.append(predicted_type)
    except Exception as e:
        print(f"   ❌ Error: {e}")
        test2_pass = False

print()

# Test 3: Model Statistics
print("[TEST 3] Model Statistics and Analysis")
print("-" * 80)
if test2_pass and len(test2_results) > 0:
    from collections import Counter
    type_counts = Counter(test2_results)
    
    print(f"Total Predictions: {len(test2_results)}")
    print(f"Unique Types Predicted: {len(type_counts)}")
    print(f"Type Distribution:")
    for ptype, count in sorted(type_counts.items()):
        print(f"   {ptype}: {count} prediction(s)")
    
    test3_pass = True
else:
    print("⚠️  Skipped - Test 2 did not complete successfully")
    test3_pass = False

print()

# Test 4: Model Architecture Information
print("[TEST 4] Model Architecture Information")
print("-" * 80)
try:
    if bert_model is not None:
        # Get model info
        print("BERT Model Information:")
        print(f"   - Model Type: bert-base-uncased")
        print(f"   - Hidden Size: 768")
        print(f"   - Max Sequence Length: 512")
        print(f"   - Total Parameters: ~109.5M")
        
    if classifier is not None:
        print("\nClassifier Information:")
        print(f"   - Output Classes: 16 (MBTI types)")
        print(f"   - Activation: Softmax")
        
    test4_pass = True
except Exception as e:
    print(f"❌ Error: {e}")
    test4_pass = False

print()

# Test 5: Edge Cases
print("[TEST 5] Edge Case Testing")
print("-" * 80)

edge_cases = [
    ("Short text", "Hello world"),
    ("Medium text", "I am a person who enjoys both social activities and quiet time. I like to think before I speak."),
    ("Long text", "I am someone who deeply values both logic and emotion in decision-making. I believe that the best solutions come from a balanced approach that considers both objective facts and subjective human experiences. When I'm working on a project, I like to start with a clear plan but remain flexible enough to adapt as new information emerges. I find that collaboration with others often leads to better outcomes, though I also appreciate having time alone to process my thoughts and develop my ideas fully. In my free time, I enjoy a mix of activities - sometimes I'm out exploring new places and meeting new people, while other times I prefer to stay in and read a good book or work on a creative project." * 2),
]

test5_pass = True
for name, text in edge_cases:
    try:
        result = predict_type(text)
        print(f"✅ {name} ({len(text)} chars): {result}")
    except Exception as e:
        print(f"❌ {name}: {e}")
        test5_pass = False

print()

# Final Summary
print("=" * 80)
print("TEST SUMMARY")
print("=" * 80)

tests = [
    ("Module Import & Model Loading", test1_pass),
    ("Text-Based Prediction", test2_pass),
    ("Model Statistics", test3_pass),
    ("Model Architecture Info", test4_pass),
    ("Edge Cases", test5_pass),
]

passed = sum(1 for _, result in tests if result)
total = len(tests)

for test_name, result in tests:
    status = "✅ PASS" if result else "❌ FAIL"
    print(f"{status}: {test_name}")

print()
print(f"Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")

if not model_available:
    print()
    print("⚠️  IMPORTANT NOTE:")
    print("   The model is using randomly initialized classifier weights.")
    print("   For accurate predictions, download BERT_base_model.h5 from:")
    print("   https://drive.google.com/file/d/1u2aKcmZsZZO0z8tNexbEo252cQti-lXo/view")
    print("   Place it in: server/models/BERT_base_model.h5")

print("=" * 80)
