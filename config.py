import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
ANTHROPIC_API_KEY = os.getenv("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")
OPENAI_API_KEY = os.getenv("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")
ELEVENLABS_API_KEY = os.getenv("sk_7a34fe6f00b2dbd3fa056fd66b9f4c2648ec1d4022286cb7")
TAVILY_API_KEY = os.getenv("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")
GEMINI_API_KEY = os.getenv("AQ.Ab8RN6IbI4P5OY1tmSQAToTq7RKdaZrx2s3C-ISaoavTGCgf6Q")

# Nova Identity
NOVA_NAME = "Nova"
NOVA_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # ElevenLabs Rachel voice

# Models
CLAUDE_MODEL = "claude-sonnet-4-20250514"
GPT_MODEL = "gpt-4o"
WHISPER_MODEL = "base"

# Memory
MAX_SHORT_TERM_MESSAGES = 20
MEMORY_DB_PATH = "data/memory.db"

# Audio
SILENCE_THRESHOLD = 500
SILENCE_DURATION = 2