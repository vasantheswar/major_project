import requests
import json

# Test the exact input the user provided
test_text = """INTP – The Thinker

You are curious, analytical, and love exploring ideas. You prefer logic over emotions and enjoy understanding how systems and concepts work deeply."""

url = "http://127.0.0.1:8081/predict"

# Test with the /predict endpoint (which uses Mistral)
response = requests.post(url, json={"data": test_text})
print("=== /predict endpoint (Mistral) ===")
print(f"Status Code: {response.status_code}")
print(f"Response: {json.dumps(response.json(), indent=2)}")
print()

# Test with the /predict_with_mistral endpoint for comparison
url2 = "http://127.0.0.1:8081/predict_with_mistral"
response2 = requests.post(url2, json={"data": test_text})
print("=== /predict_with_mistral endpoint (Both models) ===")
print(f"Status Code: {response2.status_code}")
print(f"Response: {json.dumps(response2.json(), indent=2)}")
