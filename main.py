import asyncio
import os
import json
from script_gen import generate_script
from voice_gen import generate_voiceover
from visual_fetch import download_visuals
from video_editor import assemble_video
from dotenv import load_dotenv

load_dotenv()

async def main():
    topic = input("Enter the topic for your video: ")
    print(f"--- Starting pipeline for topic: {topic} ---")
    
    # 1. Generate Script
    print("\n[1/4] Generating script...")
    try:
        segments = generate_script(topic)
        print(f"Generated {len(segments)} segments.")
    except Exception as e:
        print(f"Error generating script: {e}")
        return

    # 2. Generate Voiceover
    print("\n[2/4] Generating voiceover...")
    try:
        audio_files = await generate_voiceover(segments)
    except Exception as e:
        print(f"Error generating voiceover: {e}")
        return

    # 3. Fetch Visuals
    print("\n[3/4] Fetching visuals...")
    try:
        video_files = download_visuals(segments)
    except Exception as e:
        print(f"Error fetching visuals: {e}")
        return

    # 4. Assemble Video
    print("\n[4/4] Assembling video...")
    try:
        output_file_name = f"{topic.replace(' ', '_')}.mp4"
        output_path = os.path.abspath(f"output/{output_file_name}")
        assemble_video(video_files, audio_files, output_filename=output_path)
        
        if os.path.exists(output_path):
            print(f"Video file successfully saved at: {output_path}")
        else:
            print(f"Warning: Video file not found at {output_path} after assembly!")
        
        # 5. Generate Metadata (Bonus)
        from metadata_gen import generate_metadata
        print("\n[Bonus] Generating SEO metadata...")
        metadata = generate_metadata(topic)
        metadata_path = os.path.abspath(f"output/{topic.replace(' ', '_')}_metadata.json")
        with open(metadata_path, "w") as f:
            json.dump(metadata, f, indent=4)
        
        print(f"\n--- SUCCESS! ---")
        print(f"Video created: {output_path}")
        print(f"Metadata saved: {metadata_path}")
        print(f"Suggested Title: {metadata['title']}")
        
    except Exception as e:
        print(f"Error in final steps: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if not os.path.exists("output"):
        os.makedirs("output")
    asyncio.run(main())
