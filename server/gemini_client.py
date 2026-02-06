"""
Google Gemini client for MBTI personality type prediction.
Provides accurate personality analysis with detailed explanations.
"""

import google.generativeai as genai
import json
import os


def get_personality_prediction(user_text: str, api_key: str = None) -> dict:
    """
    Analyze text and predict MBTI personality type using Google Gemini.
    
    Args:
        user_text: The text to analyze
        api_key: Gemini API key (optional, will use env var if not provided)
    
    Returns:
        dict: {
            "type": "XXXX",  # 4-letter MBTI type
            "explanation": "Detailed analysis..."
        }
    """
    
    # Configure API key
    if api_key is None:
        api_key = os.environ.get("GEMINI_API_KEY")
    
    if not api_key:
        return {
            "type": "INFJ",
            "explanation": "Error: GEMINI_API_KEY not configured. Please add your API key to the .env file."
        }
    
    try:
        genai.configure(api_key=api_key)
        
        # Use Gemini 1.5 Flash for fast, accurate responses
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Comprehensive system prompt for MBTI analysis
        system_prompt = """You are an expert MBTI personality analyst specializing in text-based personality assessment.

Your task is to analyze the provided text and determine the writer's MBTI personality type based on linguistic patterns, reasoning style, and communication preferences.

**MBTI Dimensions to Analyze:**

1. **Energy Source (E/I)**:
   - **Extroversion (E)**: Outward focus, energized by social interaction, thinks by talking, mentions people/groups/external activities frequently
   - **Introversion (I)**: Inward focus, energized by solitude, internal processing, mentions thoughts/ideas/solitary activities, reflective language

2. **Information Processing (S/N)**:
   - **Sensing (S)**: Concrete details, present-focused, practical examples, sequential thinking, facts and specifics, "what is"
   - **iNtuition (N)**: Abstract concepts, future-focused, patterns and possibilities, big picture thinking, metaphors, "what could be"

3. **Decision Making (T/F)**:
   - **Thinking (T)**: Logic-based reasoning, objective analysis, principle-focused, uses words like "analyze," "logical," "efficient," impersonal tone
   - **Feeling (F)**: Value-based reasoning, empathy emphasis, harmony-focused, uses words like "feel," "care," "important to people," personal tone

4. **Lifestyle Approach (J/P)**:
   - **Judging (J)**: Structure and planning, decisive language, closure-seeking, organized, phrases like "plan," "schedule," "decide," "complete"
   - **Perceiving (P)**: Flexibility and spontaneity, exploratory language, open-ended, adaptable, phrases like "explore," "maybe," "flexible," "see what happens"

**Analysis Guidelines:**
- Pay close attention to word choice, sentence structure, and reasoning patterns
- Look for both explicit statements AND implicit linguistic indicators
- Consider the balance of evidence for each dimension
- Provide specific quotes or examples from the text as evidence
- If indicators are mixed, explain your reasoning for the final choice
- Be objective and analytical - avoid keyword matching alone

**Critical: Output ONLY valid JSON in this exact format:**
{
  "type": "XXXX",
  "explanation": "A detailed 3-4 sentence analysis that references specific evidence from the text for each MBTI dimension (E/I, S/N, T/F, J/P) and explains why this type was chosen."
}

**Example of good explanation:**
"The text shows clear Introversion (I) through reflective language and preference for solitary activities. Intuition (N) is evident in the focus on abstract concepts and future possibilities rather than concrete details. Thinking (T) dominates the decision-making style with logical analysis and objective reasoning. Judging (J) is apparent through structured planning language and preference for closure."

Now analyze the following text:"""

        # Combine system prompt with user text
        full_prompt = f"{system_prompt}\n\n\"\"\"{user_text}\"\"\""
        
        # Generate response
        response = model.generate_content(full_prompt)
        response_text = response.text.strip()
        
        # Extract JSON from response (handle code blocks)
        if "```json" in response_text:
            start = response_text.find("```json") + 7
            end = response_text.find("```", start)
            response_text = response_text[start:end].strip()
        elif "```" in response_text:
            start = response_text.find("```") + 3
            end = response_text.find("```", start)
            response_text = response_text[start:end].strip()
        
        # Parse JSON response
        try:
            result = json.loads(response_text)
            
            # Validate response structure
            if "type" not in result or "explanation" not in result:
                return {
                    "type": "INFJ",
                    "explanation": f"Error: Invalid response format. Raw response: {response_text}"
                }
            
            # Validate MBTI type format (4 letters)
            mbti_type = result["type"].strip().upper()
            if len(mbti_type) != 4:
                return {
                    "type": "INFJ",
                    "explanation": f"Error: Invalid MBTI type format '{mbti_type}'. Expected 4-letter type."
                }
            
            return {
                "type": mbti_type,
                "explanation": result["explanation"]
            }
            
        except json.JSONDecodeError as e:
            return {
                "type": "INFJ",
                "explanation": f"Error parsing response: {str(e)}. Raw response: {response_text[:200]}"
            }
    
    except Exception as e:
        return {
            "type": "INFJ",
            "explanation": f"Error calling Gemini API: {str(e)}"
        }


# Test function
if __name__ == "__main__":
    # Test with INTP description
    test_text = """INTP – The Thinker

You are curious, analytical, and love exploring ideas. You prefer logic over emotions and enjoy understanding how systems and concepts work deeply."""
    
    result = get_personality_prediction(test_text)
    print("Prediction:", result["type"])
    print("Explanation:", result["explanation"])
