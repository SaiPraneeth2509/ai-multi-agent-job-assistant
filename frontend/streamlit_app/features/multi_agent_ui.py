import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))
from ai_assistant_core.agents.orchestrator import Orchestrator
from ai_assistant_core.agents.resume_agent import ResumeAgent


def run(model=None, tokenizer=None):
    st.title("🤖 Multi-Agent Job Assistant")

    # Goal input
    goal = st.text_area(
        "Enter your goal (e.g., 'Prepare resume and apply for 3 software jobs this week')",
        "Prepare resume and apply for 3 software engineering jobs this week."
    )

    # Resume upload
    uploaded_resume = st.file_uploader("Upload your resume (PDF):", type=["pdf"])

    # Job search preferences
    st.subheader("Job Search Preferences")
    job_query = st.text_input("Job title/keywords:", "Software Engineer")
    location = st.text_input("Location:", "New York")
    num_results = st.slider("Number of jobs to fetch:", 1, 10, 3)

    # Run the multi-agent plan
    if st.button("Run Multi-Agent Plan"):
        if not goal.strip():
            st.error("Please enter a goal.")
            return

        with st.spinner("Executing multi-agent plan..."):
            orchestrator = Orchestrator()
            resume_file = uploaded_resume if uploaded_resume else None

            result = orchestrator.execute_goal(
                goal=goal,
                resume_file=resume_file,
                job_query=job_query,
                location=location,
                job_results=num_results
            )

            # Save the result to session state
            st.session_state["multi_agent_result"] = result

    # Display results if they exist in session state
    if "multi_agent_result" in st.session_state:
        result = st.session_state["multi_agent_result"]

        # Display plan
        st.subheader("Generated Plan")
        for step in result["plan"]:
            st.markdown(f"- {step}")

        # Display task assignments
        st.subheader("Task Assignments")
        for task in result["task_assignments"]:
            st.markdown(f"**{task['task']}** → {task['assigned_to']}")

        # Display jobs and skill gap analysis
        if result["jobs"]:
            st.subheader("Top Jobs Found")
            job_titles = [job["title"] for job in result["jobs"]]
            selected_job = st.selectbox("Select a job to analyze skill gaps:", job_titles)

            # Find the job data
            job_data = next(job for job in result["jobs"] if job["title"] == selected_job)
            st.markdown(f"### [{job_data['title']}]({job_data['url']})")
            st.write(f"**Company:** {job_data['company']} | **Location:** {job_data['location']}")
            st.write(job_data['description'][:500] + "...")
            st.write("---")

            if result.get("resume_sections"):
                resume_agent = ResumeAgent(llm_model=model, tokenizer=tokenizer)
                resume_text = " ".join(result["resume_sections"].values())
                resume_skills = result["resume_sections"].get("skills", "").split(",")
                job_skills = resume_agent.extract_skills_from_job(job_data["description"])
                skill_gap = resume_agent.find_skill_gap(resume_skills, job_skills)

                # ATS Score
                ats_score = resume_agent.compute_ats_score(resume_text, job_data["description"], resume_skills, job_skills)

                st.subheader("Skill Gap Analysis")
                st.markdown(f"**Matched Skills:** {', '.join(skill_gap['matched']) if skill_gap['matched'] else 'None'}")
                st.markdown(f"**Missing Skills:** {', '.join(skill_gap['missing']) if skill_gap['missing'] else 'None'}")

                st.subheader("ATS Score")
                st.metric(label="ATS Match Score", value=f"{ats_score} %")


               
