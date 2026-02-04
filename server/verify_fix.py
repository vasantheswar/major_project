
import sys
import os

# Ensure server directory is in path
sys.path.append(os.path.join(os.getcwd(), 'server'))

try:
    from predict_types import predict_type
    print("Successfully imported predict_type")
except Exception as e:
    print(f"Import Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

test_samples = [
    ("Extrovert", "I love meeting new people and going to parties! I am the life of the party."),
    ("Introvert", "I prefer staying home and reading a book. I enjoy my solitude."),
    ("Thinking", "Logic and facts are most important. I analyze data objectively."),
    ("Feeling", "I care deeply about how others feel. Harmony is essential to me.")
]

print("\nRunning verification...")
results = []
for name, text in test_samples:
    try:
        pred = predict_type(text)
        print(f"Input ({name}): {pred}")
        results.append(pred)
    except Exception as e:
        print(f"Error for {name}: {e}")

if len(set(results)) > 1:
    print("\nSUCCESS: Model produced distinct outputs.")
else:
    print("\nFAILURE: Model produced identical outputs.")
    print(f"Outputs: {results}")

