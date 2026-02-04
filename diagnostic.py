import sys
import os

# Suppress warnings for cleaner output
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import warnings
warnings.filterwarnings('ignore')

print("Starting Diagnostic...")
try:
    from server.predict_types import predict_type, model_available, bert_model, classifier, per_types
except ImportError:
    # Handle running from inside server dir vs root
    sys.path.append('server')
    from predict_types import predict_type, model_available, bert_model, classifier, per_types

import numpy as np
import tensorflow as tf

print(f"Model Available: {model_available}")

if not model_available:
    print("FATAL: Model is not available. This causes static fallback 'INFP'.")
    sys.exit(0)

print("Checking components:")
print(f"BERT Model: {'Loaded' if bert_model else 'None'}")
print(f"Classifier: {'Loaded' if classifier else 'None'}")

# Check weights
try:
    # Inspect first layer weights of classifier
    weights = classifier.get_weights()
    if not weights:
        print("Classifier has NO weights (unbuilt?)")
    else:
        print(f"Classifier weight stats: Mean={np.mean(weights[0])}, Std={np.std(weights[0])}")
except Exception as e:
    print(f"Classifier inspection failed: {e}")

# Run predictions
inputs = [
    "I love parties and meeting people!", 
    "I prefer to be alone and read books.",
    "Logic is more important than feelings."
]

print("\nRunning Predictions:")
for text in inputs:
    print(f"\nInput: {text}")
    try:
        # Replicate predict_types logic to get probabilities
        from server.predict_types import clean_text, tokenizer, maxlen
        
        cleaned = clean_text(text)
        encoding = tokenizer(cleaned, max_length=maxlen, truncation=True, padding='max_length', return_tensors='tf')
        bert_output = bert_model(encoding['input_ids'])
        cls_output = bert_output.last_hidden_state[:, 0, :]
        preds = classifier(cls_output)
        probs = preds.numpy()[0]
        
        print("Probabilities:")
        top_indices = probs.argsort()[-3:][::-1]
        for idx in top_indices:
            print(f"  {per_types[idx]}: {probs[idx]:.4f}")
            
        print(f"Final Prediction: {per_types[np.argmax(probs)]}")
        
    except Exception as e:
        print(f"Error during manual debug: {e}")
        # Call the actual function too
        print(f"Function Result: {predict_type(text)}")

