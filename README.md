# AI Powered Research & Job Assistant (Multi-Agent System)

## Overview

This project is a **Generative AI-based Research and Job Assistant** developed using a modular, **Multi-Agent System** architecture.  
It integrates multiple intelligent agents powered by Large Language Models (LLMs) to automate and streamline common tasks involved in job hunting and AI-assisted document processing.

## Key Features

The application includes the following major capabilities:
- **Document Q&A Assistant**: Ask questions and extract insights from uploaded PDFs or documents.
- **Planner Agent**: Generate structured plans for user-defined goals using LLM reasoning.
- **Job Finder**: Search for relevant job postings based on keywords and location.
- **Chat with LLM**: General-purpose conversational interface backed by an LLM.
- **Multi-Agent Assistant**: A coordinated workflow of agents for goal-driven automation including resume parsing, job matching, and skill gap analysis.

All modules are accessible via an interactive UI built with Streamlit, and the system is containerized with Docker for easy deployment.

> **Note**: This project is developed strictly for educational and learning purposes to explore and understand core concepts of Generative AI, multi-agent systems, LLM orchestration, and intelligent resume-job matching.

---

## Screenshots

> Below are some screenshots showing various features of the application:

### Document Q&A Assistant
![Multi-Agent Dashboard](screenshots/DocQA.png)

### Planner Agent
![Multi-Agent Dashboard](screenshots/PlannerAgent.png)

### Job Matching
![Job Matching](screenshots/JobFinder.png)

### Multi-Agent Job Assistant Dashboard
![Multi-Agent Dashboard](screenshots/multi-agent.png)

### ChatLLM
![Multi-Agent Dashboard](screenshots/chatLLM.png)

---

## Getting Started

```bash
git clone https://github.com/yourusername/ai-resume-assistant.git
cd ai-resume-assistant
```

## Prerequisites

- Python 3.10+
- Docker (for containerized deployment)
- Git
- (Optional) virtualenv for local development

## Install Dependencies (For Local Dev)

### Set Up Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  
venv\Scripts\activate
```
### Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application
### Run Locally with Streamlit
```bash
streamlit run frontend/streamlit_app/app.py
```

## Running with Docker
### Build the Docker Image
```bash
docker build -t resume-assistant .
```
### Run the Container
```bash
docker run -p 8501:8501 resume-assistant
```

## Project Structure
```bash 
ai-resume-assistant/
│
├── agents/                     # Planner, Resume, and Researcher agents
│   ├── orchestrator.py
│   ├── planner_agent.py
│   ├── resume_agent.py
│   └── researcher_agent.py
│
├── frontend/                   # Streamlit UI
│   └── streamlit_app/
│       └── app.py
│
├── utils/                      # Utility modules (resume parsing, job fetching, etc.)
│
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container configuration
├── README.md                   # Project documentation
└── .github/workflows/          # CI/CD configuration (optional)

```
## Deployment Options
- Local via Streamlit
- Dockerized container

## Acknowledgements
- Microsoft Phi-2 LLM
- HuggingFace Transformers
- Streamlit
- LangChain & LangGraph
- Open Source Resume Parsing 

## License 

This project is licensed under the MIT License.

You are free to use, modify, and distribute this project for educational and non-commercial purposes, provided that proper attribution is given. See the [LICENSE](./LICENSE) file for more details.

## Disclaimer
This project is intended for learning purposes only. The AI agents and LLM models used may produce inaccurate or biased results in real-world scenarios. Always validate critical information before use.