# 🤖 JARVIS - AI Voice Assistant

<div align="center">

![JARVIS](https://img.shields.io/badge/JARVIS-AI%20Assistant-red?style=for-the-badge&logo=robot&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AI Powered](https://img.shields.io/badge/AI-Powered-00D4AA?style=for-the-badge&logo=openai&logoColor=white)
![Voice Control](https://img.shields.io/badge/Voice-Controlled-FF6B6B?style=for-the-badge&logo=microphone&logoColor=white)

*Your personal AI assistant inspired by Tony Stark's JARVIS*

[Features](#-features) • [Quick Start](#-quick-start) • [Commands](#-voice-commands) • [Setup](#-installation)

</div>

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🎤 Voice Interaction
- **🗣️ Wake Word Detection** - Activate with "Jarvis"
- **🎧 Speech Recognition** - Google Speech API integration
- **🔊 Text-to-Speech** - Natural voice responses
- **⚡ Real-time Processing** - Instant command execution

</td>
<td width="50%">

### 🧠 AI Intelligence
- **🤖 OpenAI Integration** - DeepSeek R1 model
- **💬 Natural Conversations** - Context-aware responses
- **📰 News Updates** - Latest news fetching
- **🎵 Music Control** - YouTube music playback

</td>
</tr>
</table>

---

## 🚀 Quick Start

### 📋 Prerequisites

```bash
# Python 3.8 or higher
python --version

# Required packages
pip install -r requirements.txt
```

### ⚙️ Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd "Project 3/Jarvis"

# Install dependencies
pip install speech_recognition pyttsx3 pygame gtts openai requests

# Add your API keys to main.py
# - OpenRouter API key (line 32)
# - News API key (line 16)

# Run JARVIS
python main.py
```

---

## 🎮 Voice Commands

### 🌐 Web Navigation
```
"Open Google"     → Opens Google in browser
"Open YouTube"    → Opens YouTube in browser  
"Open LinkedIn"   → Opens LinkedIn in browser
```

### 🎵 Music Control
```
"Play [song]"     → Plays song from music library
"Play cold"       → Plays Cold by Maroon 5
"Play fearless"   → Plays Fearless by Taylor Swift
```

### 📰 Information
```
"News"           → Fetches latest Indian news
"What's the weather?" → AI-powered weather info
"Tell me about..." → General AI assistance
```

### 💬 AI Chat
```
Any other command → Processed by DeepSeek AI model
```

---

## 🏗️ Architecture

```mermaid
graph TD
    A[🎤 Microphone Input] --> B[🔍 Wake Word Detection]
    B --> C[👂 Command Listening]
    C --> D[🧠 Command Processing]
    D --> E{Command Type}
    E -->|Web| F[🌐 Browser Control]
    E -->|Music| G[🎵 YouTube Player]
    E -->|News| H[📰 News API]
    E -->|Other| I[🤖 AI Processing]
    F --> J[🔊 Voice Response]
    G --> J
    H --> J
    I --> J
```

---

## 📁 Project Structure

```
📦 Jarvis/
├── 🐍 main.py           # Core application logic
├── 🎵 musicLibrary.py   # Music database
├── 👤 client.py         # Client configurations
├── 🌐 megaenv/          # Virtual environment
├── 📄 .gitattributes    # Git configuration
└── 📖 README.md         # This file
```

---

## 🛠️ Technical Stack

<div align="center">

### 🎤 Speech Processing
![Speech Recognition](https://img.shields.io/badge/SpeechRecognition-Google%20API-4285F4?style=flat-square&logo=google)
![Text to Speech](https://img.shields.io/badge/TTS-gTTS%20%2B%20pyttsx3-FF6B35?style=flat-square)

### 🤖 AI & APIs
![OpenAI](https://img.shields.io/badge/AI-DeepSeek%20R1-00D4AA?style=flat-square&logo=openai)
![News API](https://img.shields.io/badge/News-TheNewsAPI-1DA1F2?style=flat-square&logo=rss)

### 🎵 Media & Web
![Pygame](https://img.shields.io/badge/Audio-Pygame-00599C?style=flat-square&logo=python)
![Web Browser](https://img.shields.io/badge/Browser-Webbrowser-FF7139?style=flat-square&logo=firefox)

</div>

---

## ⚡ Key Components

### 🎯 Voice Recognition Engine
```python
# Wake word detection with Google Speech API
recognizer = sr.Recognizer()
with sr.Microphone() as source:
    audio = r.listen(source, timeout=5)
    word = r.recognize_google(audio)
```

### 🧠 AI Processing
```python
# DeepSeek R1 integration via OpenRouter
client = OpenAI(base_url="https://openrouter.ai/api/v1")
completion = client.chat.completions.create(
    model="deepseek/deepseek-r1-0528:free"
)
```

### 🔊 Speech Synthesis
```python
# Dual TTS system for optimal performance
def speak(text):
    tts = gTTS(text)
    pygame.mixer.music.play()
```

---

## 🔧 Configuration

### 🔑 API Keys Setup

1. **OpenRouter API** (AI Processing)
   ```python
   api_key="sk-or-v1-YOUR_KEY_HERE"
   ```

2. **News API** (News Updates)
   ```python
   newsapi = "YOUR_NEWS_API_KEY"
   ```

### 🎵 Music Library
Add songs to `musicLibrary.py`:
```python
my_music = {
    "song_name": "youtube_url",
    "cold": "https://www.youtube.com/watch?v=WzQBAc8i73E"
}
```

---

## 🚀 Usage Examples

### 💬 Conversation Flow
```
User: "Jarvis"
JARVIS: "Yaa i am listening..."

User: "What's the weather like?"
JARVIS: "The weather today is sunny with..."

User: "Play some music"
JARVIS: "Which song would you like to play?"
```

---

## 🔮 Future Enhancements

- [ ] 🏠 Smart home integration
- [ ] 📱 Mobile app companion
- [ ] 🌍 Multi-language support
- [ ] 📊 Voice analytics dashboard
- [ ] 🔐 Voice authentication
- [ ] 🎨 GUI interface
- [ ] ☁️ Cloud synchronization

---

## 🤝 Contributing

<div align="center">

[![Contributors Welcome](https://img.shields.io/badge/Contributors-Welcome-brightgreen?style=for-the-badge&logo=github)](CONTRIBUTING.md)

</div>

1. 🍴 Fork the repository
2. 🌿 Create feature branch (`git checkout -b feature/VoiceCommand`)
3. 💾 Commit changes (`git commit -m 'Add new voice command'`)
4. 📤 Push to branch (`git push origin feature/VoiceCommand`)
5. 🔄 Open Pull Request

---

## 📄 License

<div align="center">

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

</div>

---

## 🙏 Acknowledgments

- 🎬 Inspired by Marvel's JARVIS
- 🤖 Powered by OpenAI & DeepSeek
- 🎤 Google Speech Recognition
- 📰 TheNewsAPI for news updates

---

<div align="center">

### 🌟 Show your support

Give a ⭐️ if this project helped you build your own AI assistant!

[![GitHub stars](https://img.shields.io/github/stars/yourusername/jarvis-ai?style=social)](https://github.com/yourusername/jarvis-ai)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/jarvis-ai?style=social)](https://github.com/yourusername/jarvis-ai)

---

**"Sometimes you gotta run before you can walk." - Tony Stark**

*Made with ❤️ and Python*

</div>