# AI Video Generation Pipeline

This pipeline automatically generates a YouTube-ready video from a single topic input.

## Features
- **AI Scripting**: Uses Google Gemini 1.5 Flash.
- **AI Voiceover**: Uses Microsoft Edge TTS (free, high quality).
- **Stock Visuals**: Automatically fetches relevant videos from Pexels.
- **Auto-Assembly**: Combines everything using MoviePy.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **API Keys**:
   Create a `.env` file from the `.env.template` and add your keys:
   - `GEMINI_API_KEY`: Get it from [Google AI Studio](https://aistudio.google.com/app/apikey).
   - `PEXELS_API_KEY`: Get it from [Pexels API Documentation](https://www.pexels.com/api/documentation/).

3. **FFmpeg**:
   Ensure FFmpeg is installed on your system. If not, MoviePy might download it automatically on the first run, or you can install it via:
   - Windows: `choco install ffmpeg` or download from ffmpeg.org.
   - Mac: `brew install ffmpeg`

## Usage

Run the pipeline:
```bash
python main.py
```

Enter a topic when prompted (e.g., "History of the Internet", "Benefits of Meditation").
The final video will be saved in the `output/` directory.

## Tools Summary (Assignment Requirements)
- **AI Generates Script**: Google Gemini 1.5 Flash.
- **AI Voiceover**: Edge TTS (`edge-tts` library).
- **Visuals**: Pexels API.
- **Assembly**: MoviePy (FFmpeg backend).
