import streamlit as st
import torch
from utils import planner_memory

def generate_plan(model, tokenizer, goal):
    prompt = (
        f"You are an expert planning assistant. "
        f"Create exactly 5-7 clear actionable steps for the following goal. "
        f"Do not include any preamble or repetition, only output the steps as a list.\n\n"
        f"Goal: {goal}\n\nSteps:\n1."
    )
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(model.device)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=200,
            temperature=0.5,
            top_p=0.9,
            do_sample=True
        )
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    filtered_steps = [line for line in lines if line[0].isdigit()]
    return filtered_steps

def run(model, tokenizer):
    st.title("📅 AI Planner Agent")

    if "plan_steps" not in st.session_state:
        st.session_state["plan_steps"] = planner_memory.load_plan()

    user_goal = st.text_area("Enter your goal (e.g., 'Prepare me for interview'):")

    if st.button("Generate Plan"):
        if user_goal.strip():
            with st.spinner("Generating plan..."):
                steps = generate_plan(model, tokenizer, user_goal)
                st.session_state["plan_steps"] = steps

    if st.session_state["plan_steps"]:
        st.subheader("Your Plan:")
        for i, step in enumerate(st.session_state["plan_steps"]):
            st.checkbox(step, key=f"step_{i}")

        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("Save Plan"):
                planner_memory.save_plan(st.session_state["plan_steps"])
                st.success("Plan saved successfully!")
        with col2:
            if st.button("Clear Plan"):
                planner_memory.clear_plan()
                st.session_state["plan_steps"] = []
                st.rerun()
