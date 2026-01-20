"""
Direct test of predict_types module - minimal version
"""
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Suppress TensorFlow warnings

print("Testing TypeSense AI Model...")
print("-" * 60)

try:
    from predict_types import predict_type, per_types, model_available
    
    print(f"Model Available: {model_available}")
    print(f"Personality Types ({len(per_types)}): {', '.join(per_types[:4])}...")
    
    if model_available:
        text = "I love meeting people and being social"
        result = predict_type(text)
        print(f"\nTest Prediction: {result}")
        print("SUCCESS: Model is working!")
    else:
        print("\nWARNING: Model weights not loaded")
        print("Predictions will use random initialization")
        
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()

print("-" * 60)
