# Nova — Personal AI Voice Assistant

from core.stt import listen
from core.tts import speak
from core.memory import add_message, get_history
from ai.claude_client import ask_claude
from skills.web_search import search

# Keywords that mean Nova should search the web
SEARCH_TRIGGERS = [
    "weather", "news", "today", "current", "latest", "right now",
    "price", "stock", "score", "who is", "what is happening",
    "recently", "just happened", "this week", "tonight"
]

def needs_search(text: str) -> bool:
    text_lower = text.lower()
    return any(trigger in text_lower for trigger in SEARCH_TRIGGERS)

def run_nova():
    speak("Hey, I'm Nova. I'm online and ready. How can I help you?")

    while True:
        user_input = listen()

        if not user_input:
            continue

        # Exit commands
        if any(word in user_input.lower() for word in ["goodbye nova", "shut down nova", "exit nova", "bye nova"]):
            speak("Shutting down. Goodbye Shaalik.")
            break

        # If query needs real-time info, search first
        if needs_search(user_input):
            print("🔍 Searching the web...")
            search_results = search(user_input)
            # Add search context to the query
            enhanced_input = f"{user_input}\n\nHere is current information from the web:\n{search_results}\n\nUsing this information, please answer concisely."
            add_message("user", enhanced_input)
        else:
            add_message("user", user_input)

        print("🧠 Thinking...")
        response = ask_claude(get_history())
        add_message("assistant", response)

        speak(response)

if __name__ == "__main__":
    print("🚀 Starting Nova...")
    run_nova()