import asyncio
import edge_tts
import os

async def generate_voiceover(segments, output_dir="output/audio"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    audio_files = []
    for i, segment in enumerate(segments):
        text = segment['text']
        voice = "en-US-AndrewNeural" # Good male voice
        output_file = f"{output_dir}/segment_{i}.mp3"
        
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)
        audio_files.append(output_file)
        print(f"Generated audio for segment {i}")
        
    return audio_files

if __name__ == "__main__":
    # Test
    # segments = [{"text": "Hello world"}]
    # asyncio.run(generate_voiceover(segments))
    pass
