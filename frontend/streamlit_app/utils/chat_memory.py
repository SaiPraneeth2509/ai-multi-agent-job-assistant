import os
import json
from langchain.memory import ConversationBufferMemory

MEMORY_FILE = os.path.join(os.path.dirname(__file__), "chat_history.json")

memory = ConversationBufferMemory(return_messages=True)

def load_memory():
    """Load conversation memory from disk."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
            for entry in data:
                memory.chat_memory.add_user_message(entry["user"])
                memory.chat_memory.add_ai_message(entry["assistant"])

def save_memory():
    """Save conversation memory to disk."""
    messages = memory.chat_memory.messages
    data = []
    for i in range(0, len(messages), 2):
        user_msg = messages[i].content if i < len(messages) else ""
        assistant_msg = messages[i+1].content if i+1 < len(messages) else ""
        data.append({"user": user_msg, "assistant": assistant_msg})

    # Ensure directory exists
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    
    # Save to file
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_to_memory(user_input, assistant_response):
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(assistant_response)
    save_memory()

def clear_memory():
    memory.clear()
    if os.path.exists(MEMORY_FILE):
        os.remove(MEMORY_FILE)
