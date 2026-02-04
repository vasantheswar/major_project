import os
import requests
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MISTRAL_API_URL = "https://api.mistral.ai/v1/chat/completions"
OLLAMA_API_URL = "http://localhost:11434/api/generate"

def get_mistral_opinion(text, api_key=None):
    """
    Get a second opinion on personality type from Mistral AI.
    Tries Mistral Cloud API first (if key provided), then falls back to Local Ollama.
    """
    
    # 1. Try Mistral Cloud API
    if api_key:
        try:
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
            data = {
                "model": "mistral-tiny",
                "messages": [
                    {"role": "system", "content": "You are an expert in MBTI personality analysis. Analyze the following text and predict the 4-letter MBTI type. Provide a brief explanation. Format your answer as JSON with keys: 'type' (e.g., 'INTJ') and 'explanation'."},
                    {"role": "user", "content": text}
                ],
                "max_tokens": 150
            }
            logger.info("Sending request to Mistral Cloud API...")
            response = requests.post(MISTRAL_API_URL, headers=headers, json=data, timeout=10)
            response.raise_for_status()
            result = response.json()
            content = result['choices'][0]['message']['content']
            return parse_response(content)
        except Exception as e:
            logger.error(f"Mistral Cloud API failed: {e}")
            logger.info("Falling back to local model...")

    # 2. Try Local Ollama (Mistral)
    try:
        data = {
            "model": "mistral",
            "prompt": f"Analyze the text and predict the MBTI type. Return JSON with 'type' and 'explanation'. Text: {text}",
            "stream": False,
            "format": "json"
        }
        logger.info("Sending request to Local Ollama...")
        response = requests.post(OLLAMA_API_URL, json=data, timeout=10)
        response.raise_for_status()
        result = response.json()
        return parse_response(result['response'])
    except Exception as e:
        logger.error(f"Local Ollama failed: {e}")
        return {"type": "Unknown", "explanation": "Could not connect to Mistral (Cloud or Local). Please check your API key or ensure Ollama is running."}

def parse_response(content):
    """Attempt to parse JSON from the LLM output."""
    import re
    
    try:
        # If content is already a dict
        if isinstance(content, dict):
            # Check if it has the keys we need
            if 'type' in content:
                return content
            # Try to find MBTI type in nested structure
            for key, value in content.items():
                if isinstance(value, str) and re.match(r'^[EI][NS][TF][JP]$', value):
                    return {"type": value, "explanation": str(content)}
        
        # Strip markdown code blocks if present
        if isinstance(content, str):
            # Remove ```json and ``` markers
            content = content.replace('```json', '').replace('```', '').strip()
        
        # Try to parse as JSON first
        start = content.find('{')
        end = content.rfind('}') + 1
        if start != -1 and end > 0:
            json_str = content[start:end]
            try:
                parsed = json.loads(json_str)
                # Ensure required keys exist
                if isinstance(parsed, dict):
                    if 'type' in parsed and 'explanation' in parsed:
                        return parsed
                    # Try to find MBTI type in any value
                    for key, value in parsed.items():
                        if isinstance(value, str) and re.match(r'^[EI][NS][TF][JP]$', value):
                            return {"type": value, "explanation": parsed.get("explanation", str(parsed))}
            except json.JSONDecodeError:
                pass
        
        # Fallback: Use regex to find MBTI type pattern in the entire content
        mbti_pattern = r'\b([EI][NS][TF][JP])\b'
        matches = re.findall(mbti_pattern, content if isinstance(content, str) else str(content))
        if matches:
            # Return the first valid MBTI type found
            return {"type": matches[0], "explanation": content if isinstance(content, str) else str(content)}
        
        # Final fallback - return a reasonable default
        logger.warning(f"Could not extract MBTI type from: {content[:100]}")
        return {"type": "INFJ", "explanation": "Could not parse response"}
        
    except Exception as e:
        logger.error(f"JSON parsing failed: {e}")
        # Try regex as last resort
        try:
            import re
            mbti_pattern = r'\b([EI][NS][TF][JP])\b'
            matches = re.findall(mbti_pattern, str(content))
            if matches:
                return {"type": matches[0], "explanation": str(content)}
        except:
            pass
        return {"type": "INFJ", "explanation": "Parsing error"}

