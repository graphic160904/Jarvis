````markdown
# 🎙️ Jarvis - Python Voice Assistant

Jarvis is a Python-based voice assistant that mimics basic capabilities of popular assistants like Google Assistant or Alexa. It can respond to voice commands, open websites, play music, fetch news, and use Gemini AI to answer queries conversationally.

---

## 🚀 Features

- Wake word: `Jarvis`
- Voice recognition using `speech_recognition`
- Text-to-speech using `gTTS` + `pygame`
- Conversational AI responses via **Gemini 2.0 Flash**
- News fetching using **NewsAPI**
- Open commonly used websites (Google, YouTube, Facebook, LinkedIn)
- Custom music playback (You can link your own songs via `musicLibrary.py`)

---

## 📦 Requirements

Install dependencies:

```bash
pip install -r requirements.txt
````

Recommended dependencies:

```txt
speechrecognition
pygame
gtts
requests
google-generativeai
pyttsx3
```

You also need to install a FLAC converter for `speech_recognition`. macOS users can use:

```bash
brew install flac
```

---

## 🔑 API Keys

You will need:

* **Google Gemini API Key** → [Get it here](https://makersuite.google.com/app)
* **NewsAPI Key** → [Get it here](https://newsapi.org/)

---

## 🔧 Setup

Create a `.env` file in your project root:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
NEWSAPI_KEY=your_newsapi_key_here
```

Update your Python code to use `os.getenv("GOOGLE_API_KEY")` instead of hardcoding keys.

---

## 📁 File Structure

```
Jarvis/
│
├── main.py                # Main logic and loop
├── musicLibrary.py        # Dictionary of song names and URLs
├── requirements.txt       # Python dependencies
├── .env                   # (Not pushed) API keys
├── README.md              # This file
```

---

## 💬 Example Commands

* “Jarvis” → wake word
* “Open Google”
* “Play <songname>”
* “Give me the news”
* “What is machine learning?”
