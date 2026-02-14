import requests
import os
from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

def fetch_stock_video(query, output_path):
    if not PEXELS_API_KEY:
        raise ValueError("PEXELS_API_KEY not found in environment variables")
        
    headers = {"Authorization": PEXELS_API_KEY}
    url = f"https://api.pexels.com/videos/search?query={query}&per_page=1"
    
    response = requests.get(url, headers=headers)
    data = response.json()
    
    if data.get("videos"):
        video = data["videos"][0]
        # Try to find a high quality landscape video
        best_file = None
        for file in video["video_files"]:
            # Prefer HD or higher
            if file["width"] >= 1920 and file["height"] >= 1080:
                best_file = file
                break
        
        # If no HD, take the first one that is at least somewhat large
        if not best_file:
            best_file = video["video_files"][0]

        video_url = best_file["link"]
        video_data = requests.get(video_url).content
        with open(output_path, "wb") as f:
            f.write(video_data)
        return output_path
    return None

def download_visuals(segments, output_dir="output/visuals"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    video_files = []
    for i, segment in enumerate(segments):
        query = segment['visual_description']
        output_path = f"{output_dir}/segment_{i}.mp4"
        print(f"Fetching video for: {query}")
        video_file = fetch_stock_video(query, output_path)
        if video_file:
            video_files.append(video_file)
        else:
            print(f"Warning: No video found for '{query}'")
            video_files.append(None)
            
    return video_files

if __name__ == "__main__":
    # Test
    # download_visuals([{"visual_description": "nature"}])
    pass
