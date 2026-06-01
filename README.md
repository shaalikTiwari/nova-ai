# Nova — Personal AI Voice Assistant

Nova is an intelligent voice assistant that runs entirely on your local machine.
Built with Python, Whisper, Llama 3.2, and Tavily web search.

## Features
- 🎙️ Voice input via OpenAI Whisper (runs locally)
- 🧠 AI responses via Llama 3.2 (runs locally via Ollama)
- 🔍 Real-time web search via Tavily
- 🗣️ Voice output via Mac TTS
- 💾 Conversation memory within sessions
- 🌐 Weather, news, and live data lookup

## Tech Stack
- Python 3.11
- faster-whisper (speech to text)
- Ollama + Llama 3.2 (AI brain)
- Tavily API (web search)
- SpeechRecognition + PyAudio (mic input)

## Setup

### Prerequisites
- Mac (Apple Silicon recommended)
- Python 3.11+
- Ollama installed (ollama.com)

### Installation
```bash
git clone https://github.com/YOUR_USERNAME/nova-ai
cd nova-ai
python3 -m venv nova_env
source nova_env/bin/activate
pip install -r requirements.txt
ollama pull llama3.2
```

### Configuration
Create a `.env` file:
TAVILY_API_KEY=your_tavily_key_here

### Run
```bash
python main.py
```

## Roadmap
- [ ] Wake word detection ("Hey Nova")
- [ ] Visual desktop interface
- [ ] Long-term memory across sessions
- [ ] Google Calendar integration
- [ ] Multi-AI routing (Claude, GPT-4, Gemini)
- [ ] Custom voice cloning

## Author
Built by Shaalik — CS student, 3rd year
