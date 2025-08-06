from sentence_transformers import SentenceTransformer, util
import torch
import re

class ResumeAgent:
    def __init__(self, llm_model=None, tokenizer=None):
        """
        Initialize ResumeAgent with:
        - llm_model and tokenizer (for LLM-based optimization)
        - SentenceTransformer for semantic similarity
        """
        self.llm_model = llm_model
        self.tokenizer = tokenizer
        self.embed_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    def match_jobs(self, resume_text, job_postings):
        """
        Match resume with job descriptions and rank them by similarity score.
        """
        results = []
        for job in job_postings:
            score = self.compute_similarity(resume_text, job["description"])
            results.append({
                "title": job["title"],
                "description": job["description"],
                "company": job.get("company", "Unknown"),
                "location": job.get("location", "Unknown"),
                "url": job.get("url", ""),
                "score": round(score * 100, 2)
            })
        results.sort(key=lambda x: x["score"], reverse=True)
        return results

    def compute_similarity(self, text1, text2):
        """
        Compute cosine similarity between two texts using embeddings.
        """
        emb1 = self.embed_model.encode(text1, convert_to_tensor=True)
        emb2 = self.embed_model.encode(text2, convert_to_tensor=True)
        return float(util.cos_sim(emb1, emb2))

    def extract_skills_from_job(self, job_desc):
        """
        Use LLM to extract technical skills from a job description.
        """
        if not self.llm_model or not self.tokenizer:
            raise ValueError("LLM model and tokenizer must be provided for skill extraction.")

        prompt = (
            "Extract only the technical skills (e.g., programming languages, frameworks, cloud platforms, tools) "
            "from the following job description. Return them as a comma-separated list:\n\n"
            f"{job_desc}\n\nSkills:"
        )
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(self.llm_model.device)
        with torch.no_grad():
            outputs = self.llm_model.generate(**inputs, max_new_tokens=150)
        skills_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        return [s.strip() for s in skills_text.split(",") if s.strip()]

    def find_skill_gap(self, resume_skills, job_skills):
        """
        Compare resume skills with job skills (semantic similarity).
        """
        matched = []
        missing = []

        for job_skill in job_skills:
            max_similarity = 0
            for res_skill in resume_skills:
                sim = util.cos_sim(
                    self.embed_model.encode(job_skill),
                    self.embed_model.encode(res_skill)
                ).item()
                if sim > max_similarity:
                    max_similarity = sim
            if max_similarity > 0.7:
                matched.append(job_skill)
            else:
                missing.append(job_skill)

        return {"matched": matched, "missing": missing}

    def compute_ats_score(self, resume_text, job_desc, resume_skills, job_skills):
        """
        Compute ATS score based on semantic similarity and skill match ratio.
        """
        semantic_sim = self.compute_similarity(resume_text, job_desc) * 100
        matched_skills = [s for s in job_skills if s.lower() in [r.lower() for r in resume_skills]]
        skill_match_ratio = (len(matched_skills) / len(job_skills) * 100) if job_skills else 0
        ats_score = 0.6 * semantic_sim + 0.4 * skill_match_ratio
        return round(ats_score, 2)
