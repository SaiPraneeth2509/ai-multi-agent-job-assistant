import streamlit as st
import torch
from utils import chat_memory

# Load memory on startup
chat_memory.load_memory()

# Generate LLM response with safe token management
def generate_response(model, tokenizer, prompt, max_new_tokens=150):
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(model.device)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,  # Only generate up to 150 new tokens
            temperature=0.7,
            do_sample=True,
            top_p=0.9
        )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)


def run(model, tokenizer):
    st.title("💬 Chat with Persistent Memory")

    # Display memory
    messages = chat_memory.memory.chat_memory.messages
    if messages:
        st.subheader("Conversation History")
        for i, msg in enumerate(messages):
            if i % 2 == 0:
                st.markdown(f"**You:** {msg.content}")
            else:
                st.markdown(f"**Assistant:** {msg.content}")
    else:
        st.info("No previous chat history.")

    user_input = st.text_area("Your message:")

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Send"):
            if user_input.strip():
                # Build previous conversation context
                previous_conversation = "\n".join(
                    [f"You: {m.content}" if i % 2 == 0 else f"Assistant: {m.content}" 
                     for i, m in enumerate(messages)]
                )
                context = previous_conversation + f"\nYou: {user_input}\nAssistant:"

                # Context trimming to avoid token overflow
                MAX_CONTEXT_TOKENS = 800
                encoded_context = tokenizer.encode(context, add_special_tokens=False)
                if len(encoded_context) > MAX_CONTEXT_TOKENS:
                    encoded_context = encoded_context[-MAX_CONTEXT_TOKENS:]
                    context = tokenizer.decode(encoded_context, skip_special_tokens=True)

                # Generate response
                response = generate_response(model, tokenizer, context)
                chat_memory.add_to_memory(user_input, response)
                st.rerun()

    with col2:
        if st.button("Clear Memory"):
            chat_memory.clear_memory()
            st.rerun()
