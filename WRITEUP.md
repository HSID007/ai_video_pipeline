# Assignment Write-up (Draft)

## Tools Used
- **Script & Metadata**: Google Gemini 2.5 Flash Lite and Gemini 3 Pro Image 
- **Voiceover**: Microsoft Edge TTS (`edge-tts` Python library) - provides natural-sounding neural voices without API costs.
- **Visuals**: Pexels API - used to fetch high-quality stock footage matching the script's visual descriptions.
- **Video Assembly**: MoviePy & FFmpeg - handles the synchronization of audio tracks, video loops, and concatenation.
- **Environment Management**: Python `dotenv` and `pip` for dependency management.

## Biggest Challenge
The biggest challenge was ensuring the video duration matched the variable length of the AI-generated narration. Since stock videos from Pexels have fixed durations, I implemented a looping logic (`video_clip.loop(duration=audio_clip.duration)`) to ensure the visual content stays on screen as long as the voiceover is speaking. This required precise handling of timestamps and clip durations.

## Future Improvements
1. **Dynamic Subtitles**: Using Word-level timestamps from the TTS to burn subtitles directly into the video for better engagement.
2. **AI Image Generation**: Integrating Stable Diffusion or DALL-E 3 for cases where stock footage cannot be found for specific or abstract concepts.
3. **Automated Upload**: Implementing an OAuth flow to automatically upload the final MP4 to YouTube with the generated SEO metadata.
4. **Transition Effects**: Adding fade-ins and smooth transitions between segments to improve the "premium" feel of the output.
