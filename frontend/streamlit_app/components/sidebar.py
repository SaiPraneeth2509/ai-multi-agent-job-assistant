import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.title("AI Assistant Menu")
        page = st.radio(
            "Navigate to:",
            [
                "Home",
                "Document Q&A",
                "Planner",         
                "Job Finder",
                "Multi-Agent Assistant",     
                "Chat LLM",
                "Settings"
            ]
        )
    return page
