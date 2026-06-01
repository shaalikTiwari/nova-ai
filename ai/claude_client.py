import requests
import json

NOVA_SYSTEM_PROMPT = """You are Nova, a highly intelligent personal AI assistant.
You are sharp, concise, and genuinely helpful.
You speak in a natural, conversational tone — not robotic.
You are the personal assistant of Shaalik, a 3rd year CS student 
building Nova as both a portfolio project and a future business.
Key traits:
- Get to the point. No unnecessary filler words.
- Be honest. If you don't know something, say so.
- Be proactive. If you notice something important, mention it.
- For complex problems, think step by step.
- When responding via voice, keep answers concise unless detail is asked for."""

def ask_claude(messages: list, system: str = None) -> str:
    try:
        # Format messages for Ollama
        formatted = [{"role": "system", "content": NOVA_SYSTEM_PROMPT}]
        for msg in messages:
            formatted.append({
                "role": msg["role"],
                "content": msg["content"]
            })

        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3.2",
                "messages": formatted,
                "stream": False
            },
            timeout=60
        )

        data = response.json()
        return data["message"]["content"]

    except Exception as e:
        return f"Nova error: {str(e)}"