from utils import resume_utils
from .resume_agent import ResumeAgent
from .planner_agent import PlannerAgent
from .researcher_agent import ResearcherAgent
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch,logging

class Orchestrator:
    def __init__(self, model_name="microsoft/phi-2"):
        logging.info(f"Loading model: {model_name} ...")
        # Load the planner LLM
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float32, device_map="auto")
        logging.info("Model loaded successfully!")
        # Initialize agents
        self.planner = PlannerAgent(self.model, self.tokenizer)
        self.resume_agent = ResumeAgent(llm_model=self.model, tokenizer=self.tokenizer)
        self.researcher = ResearcherAgent()
        
    
    def _clean_memory(self):
        """Force cleanup of GPU/CPU cache."""
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        torch.cuda.ipc_collect() if torch.cuda.is_available() else None
        
    def execute_goal(self, goal, resume_file=None, job_query=None, location=None, job_results=3):
        """
        Execute a high-level goal by coordinating multiple agents.
        """
        response = {}
        try:
            logging.info("Step 1: Generating plan...")
            plan = self.planner.generate_plan(goal)
            response["plan"] = plan
            logging.info(f"Plan generated: {plan[:100]}...")

            self._clean_memory()

            logging.info("Step 2: Assigning tasks...")
            assignments = self.planner.assign_tasks(plan)
            response["task_assignments"] = assignments
            logging.info(f"Tasks assigned: {assignments}")

            self._clean_memory()

            if job_query and location:
                logging.info("Step 3: Searching jobs...")
                response["jobs"] = self.researcher.search_jobs(job_query, location, results=job_results)
                logging.info(f"Jobs found: {len(response['jobs'])}")
            else:
                response["jobs"] = []

            self._clean_memory()

            if resume_file:
                logging.info("Step 4: Extracting resume sections...")
                resume_text = resume_utils.extract_text_from_resume(resume_file)

                # Trim long resumes (avoid large context overload)
                if len(resume_text) > 4000:
                    logging.warning("Resume text is too long. Trimming to 4000 characters.")
                    resume_text = resume_text[:4000]

                sections = resume_utils.extract_sections(resume_text)
                response["resume_text"] = resume_text
                response["resume_sections"] = sections
                logging.info(f"Resume sections extracted: {list(sections.keys())}")
            else:
                response["resume_sections"] = {}

            self._clean_memory()

        except Exception as e:
            logging.error(f"Error during orchestrator execution: {e}")
            raise e

        return response