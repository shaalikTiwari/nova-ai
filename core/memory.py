# Memory module — handles short term and long term memory

conversation_history = []  # short term — lives during the session

def add_message(role: str, content: str):
    """Add a message to conversation history"""
    conversation_history.append({
        "role": role,
        "content": content
    })
    # Keep only last 20 messages to avoid hitting token limits
    if len(conversation_history) > 20:
        conversation_history.pop(0)

def get_history() -> list:
    """Get full conversation history"""
    return conversation_history

def clear_history():
    """Clear conversation history"""
    conversation_history.clear()
    print("Memory cleared.")