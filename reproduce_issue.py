import sys
import os

# Ensure we can import from server
sys.path.append(os.path.join(os.getcwd(), 'server'))

from server.predict_types import predict_type

test_inputs = [
    "I love going to parties and meeting new people! It gives me so much energy to be around a crowd.", # Extroverted
    "I prefer staying at home and reading a book. Solitude is where I recharge my battery.", # Introverted
    "Logic and facts are most important. I analyze data before making any decisions.", # Thinking
    "I care deeply about how others feel. Harmony is essential and I make decisions based on values.", # Feeling
    "I like to plan everything in advance and make sure I'm prepared for anything.", # Judging
    "I am very spontaneous and like to go with the flow. Structure feels suffocating." # Perceiving
]

print("--- Starting Prediction Test ---")
for text in test_inputs:
    print(f"\nInput: {text}")
    try:
        prediction = predict_type(text)
        print(f"Prediction: {prediction}")
    except Exception as e:
        print(f"Error: {e}")
print("\n--- Test Complete ---")
