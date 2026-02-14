import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

def generate_metadata(topic):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {"title": topic, "description": "AI generated video.", "tags": []}
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('models/gemini-3-pro-image')
    
    prompt = f"""
    Generate YouTube metadata for a video about '{topic}'.
    Return a JSON with:
    1. 'title': A catchy, SEO-friendly title.
    2. 'description': A detailed description with keywords.
    3. 'tags': A list of relevant tags.
    
    Only return the JSON.
    """
    
    try:
        response = model.generate_content(prompt)
        metadata = json.loads(response.text.replace("```json", "").replace("```", "").strip())
        return metadata
    except:
        return {"title": f"{topic} Video", "description": f"A comprehensive guide to {topic}.", "tags": [topic, "AI"]}

if __name__ == "__main__":
    pass
