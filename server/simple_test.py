"""
Simple test to check model loading and basic functionality
"""
import sys
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("TypeSense AI - Model Loading Test")
print("=" * 80)
print()

try:
    print("Step 1: Importing predict_types module...")
    from predict_types import predict_type, per_types, model_available
    print("✅ Module imported successfully!")
    print(f"   Model available: {model_available}")
    print(f"   Personality types: {len(per_types)} types")
    print()
    
    if model_available:
        print("Step 2: Testing prediction with sample text...")
        sample_text = "I love meeting new people and going to parties. I get energized by social interactions."
        print(f"   Sample: {sample_text[:60]}...")
        
        result = predict_type(sample_text)
        print(f"✅ Prediction successful!")
        print(f"   Predicted type: {result}")
        print()
        
        print("Step 3: Testing with multiple samples...")
        samples = [
            "I prefer spending time alone with my thoughts and books.",
            "I focus on facts and practical solutions to problems.",
            "I enjoy exploring possibilities and thinking about the future."
        ]
        
        for i, text in enumerate(samples, 1):
            pred = predict_type(text)
            print(f"   Test {i}: {pred}")
        
        print()
        print("=" * 80)
        print("✅ All tests completed successfully!")
        print("=" * 80)
    else:
        print("⚠️  Model not available - cannot run predictions")
        print("   This is expected if model weights are not downloaded")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
