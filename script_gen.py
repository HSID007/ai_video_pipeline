import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

def generate_script(topic):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables")
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('models/gemini-2.5-flash-lite')
    
    prompt = f"""
    Create a short, engaging YouTube video script about '{topic}'.
    The script should be divided into 5-7 segments
    For each segment, provide:
    1. 'text': The spoken narration.
    2. 'visual_description': A brief description of what should be shown on screen (e.g., 'A close-up of a person typing on a laptop').
    
    Format the output as a JSON list of objects.
    Example:
    [
        {{"text": "Welcome to our video about AI.", "visual_description": "Robotic hand shaking a human hand"}},
        ...
    ]
    Only return the JSON. No preamble or postamble.
    """
    
    response = model.generate_content(prompt)
    script_json = response.text.replace("```json", "").replace("```", "").strip()
    return json.loads(script_json)

if __name__ == "__main__":
    # Test
    # print(generate_script("The future of space travel"))
    pass
