import streamlit as st
from components.sidebar import render_sidebar
from utils.model_loader import get_model
import features.doc_rag_ui as doc_rag_ui
import features.chat_llm_ui as chat_llm_ui
import features.settings_ui as settings_ui
import features.planner_ui as planner_ui 
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Load model once at startup
model, tokenizer = get_model()

# Configure page
st.set_page_config(page_title="AI Assistant", layout="wide")

# Render Sidebar Menu
page = render_sidebar()

# Page Routing
if page == "Home":
    st.title("🏠 AI Workspace Assistant")
    st.write("""
        Welcome to **AI Assistant** – your LLM-powered workspace for:
        - 📄 **Document Q&A**  
        - 💼 **Resume & Job Assistant**  
        - 📅 **AI Planner Agent**  
        - 💬 **Chat with LLMs**  
        - ⚙️ **Settings**
    """)
    st.subheader("Quick Links")
    if st.button("Go to Document Q&A"):
        st.session_state['page'] = 'Document Q&A'
        st.experimental_rerun()
    if st.button("Go to Chat LLM"):
        st.session_state['page'] = 'Chat LLM'
        st.experimental_rerun()

elif page == "Document Q&A":
    doc_rag_ui.run(model, tokenizer)

elif page == "Planner":
    planner_ui.run(model, tokenizer)

elif page == "Job Finder":
    from features import job_finder_ui
    job_finder_ui.run(model, tokenizer)
    
elif page == "Multi-Agent Assistant":
    from features import multi_agent_ui
    multi_agent_ui.run(model, tokenizer)
    
elif page == "Chat LLM":
    chat_llm_ui.run(model, tokenizer)

elif page == "Settings":
    settings_ui.run()
