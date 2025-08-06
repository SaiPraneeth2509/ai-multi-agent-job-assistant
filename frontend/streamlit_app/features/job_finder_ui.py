import streamlit as st
from utils.job_fetcher import fetch_jobs

def run(model=None, tokenizer=None):
    st.title("🔍 Job Finder (Real-time)")

    query = st.text_input("Enter job title or keyword:", "Python Developer")
    location = st.text_input("Enter location:", "New York")
    results = st.slider("Number of results:", 1, 10, 5)

    if st.button("Find Jobs"):
        with st.spinner("Fetching jobs..."):
            try:
                jobs = fetch_jobs(query, location, results)
                if not jobs:
                    st.warning("No jobs found for your search.")
                else:
                    st.subheader(f"Top {len(jobs)} Jobs:")
                    for i, job in enumerate(jobs, 1):
                        st.markdown(f"### {i}. [{job['title']}]({job['url']})")
                        st.markdown(f"**Company:** {job['company']} | **Location:** {job['location']}")
                        st.write(job['description'][:250] + "...")
                        st.write("---")
            except Exception as e:
                st.error(f"Error fetching jobs: {e}")
