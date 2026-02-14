from moviepy import VideoFileClip, AudioFileClip, concatenate_videoclips, vfx
import os

def assemble_video(video_paths, audio_paths, output_filename="final_video.mp4"):
    clips = []
    target_res = (1920, 1080)
    
    try:
        for v_path, a_path in zip(video_paths, audio_paths):
            if not v_path or not os.path.exists(v_path):
                print(f"Skipping missing video: {v_path}")
                continue
                
            video_clip = VideoFileClip(v_path)
            audio_clip = AudioFileClip(a_path)
            
            # Resize and Crop to fill the screen (target_res)
            w, h = video_clip.size
            target_w, target_h = target_res
            scale_factor = max(target_w / w, target_h / h)
            
            # Chain transformations and ensure audio is set
            processed_clip = (video_clip
                              .resized(scale_factor)
                              .cropped(x_center=video_clip.w * scale_factor / 2, 
                                       y_center=video_clip.h * scale_factor / 2, 
                                       width=target_w, 
                                       height=target_h))
            
            if processed_clip.duration < audio_clip.duration:
                processed_clip = processed_clip.with_effects([vfx.Loop(duration=audio_clip.duration)])
            else:
                processed_clip = processed_clip.with_duration(audio_clip.duration)
                
            processed_clip = processed_clip.with_audio(audio_clip)
            clips.append(processed_clip)
            
            # We don't close video_clip/audio_clip here because processed_clip depends on them
            # MoviePy v2 handles some of this, but it's safer to keep them alive until assembly
            
        if not clips:
            print("No clips to assemble.")
            return None
            
        print(f"Assembling {len(clips)} clips...")
        final_clip = concatenate_videoclips(clips, method="compose")
        final_clip.write_videofile(output_filename, fps=24, codec="libx264", audio_codec="aac")
        final_clip.close()
        
    finally:
        # Explicitly close all clips to free up FFmpeg handles
        for clip in clips:
            try:
                clip.close()
            except:
                pass
                
    return output_filename

if __name__ == "__main__":
    # Test
    pass
