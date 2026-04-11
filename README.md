<p align="center">
  <img src="docs/assets/logo.png" width="200" alt="AI Video Pipeline Logo">
</p>

# 🎬 AI Video Generation Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Gemini 1.5](https://img.shields.io/badge/AI-Gemini%201.5%20Flash-orange)](https://deepmind.google/technologies/gemini/)

An automated, end-to-end pipeline that transforms a simple topic into a fully-produced, high-quality video with AI-generated scripts, voiceovers, and relevant stock footage.

## ✨ Features

- 🧠 **AI Scripting**: Leverages **Google Gemini 1.5 Flash** for creative, context-aware script generation.
- 🎙️ **Premium Voiceover**: Neural text-to-speech using **Microsoft Edge TTS** (free, high-fidelity voices).
- 📹 **Smart Visuals**: Automated retrieval of 4K/HD stock footage via **Pexels API**.
- 🎞️ **Auto-Assembly**: Professional video composition and rendering using **MoviePy**.
- 📈 **SEO Ready**: Automatically generates optimized titles, descriptions, and tags.

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10 or higher
- [FFmpeg](https://ffmpeg.org/download.html) installed and added to PATH.

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/ai_video_pipeline.git
cd ai_video_pipeline

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Copy the template environment file and add your API keys:
```bash
cp .env.example .env
```
Edit `.env` and provide:
- `GEMINI_API_KEY`: [Google AI Studio](https://aistudio.google.com/app/apikey)
- `PEXELS_API_KEY`: [Pexels API](https://www.pexels.com/api/documentation/)

### 4. Run the Pipeline
```bash
python main.py
```
Enter your topic (e.g., *"The Future of Mars Colonization"*) and watch the magic happen!

---

## 📁 Project Structure

```text
ai_video_pipeline/
├── docs/                 # Documentation & assets
│   ├── assets/           # Logos and branding
│   └── examples/         # Sample output videos
├── output/               # Default output directory (ignored by git)
├── scripts/              # Utility and helper scripts
├── main.py               # Main entry point & orchestration
├── script_gen.py         # Gemini-powered script generation
├── voice_gen.py          # Edge-TTS voiceover generation
├── visual_fetch.py       # Pexels API integration for visuals
├── video_editor.py       # MoviePy assembly logic
├── metadata_gen.py       # SEO metadata generation
├── requirements.txt      # Python dependencies
├── .env.example          # Template for environment variables
└── LICENSE               # MIT License
```

---

## 🛠️ Built With

*   [Google Gemini](https://ai.google.dev/) - LLM for scripting
*   [Edge-TTS](https://github.com/rany2/edge-tts) - Neural Text-to-Speech
*   [Pexels API](https://www.pexels.com/api/) - Stock footage provider
*   [MoviePy](https://zulko.github.io/moviepy/) - Video editing framework

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
<p align="center">Made with ❤️ by the AI Video Pipeline Team</p>
