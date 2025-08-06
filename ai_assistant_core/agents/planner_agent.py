import torch

class PlannerAgent:
    def __init__(self, model, tokenizer):
        self.model = model
        self.tokenizer = tokenizer

    def generate_plan(self, goal, max_steps=6):
        """
        Generate a list of steps based on the given goal.
        """
        prompt = (
            f"You are a task planning AI. Break down the following goal into {max_steps} actionable steps. "
            f"Each step should be clear and concise.\n\nGoal: {goal}\n\nSteps:\n1."
        )

        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024).to(self.model.device)
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=200,
                temperature=0.5,
                top_p=0.9,
                do_sample=True
            )
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        steps = [line.strip() for line in response.split("\n") if line.strip() and line[0].isdigit()]
        return steps

    def assign_tasks(self, steps):
        """
        Assigns tasks to specific agents (basic logic).
        For now, we'll use simple keyword-based routing.
        """
        task_map = []
        for step in steps:
            if "resume" in step.lower() or "skills" in step.lower():
                agent = "Resume Agent"
            elif "job" in step.lower() or "search" in step.lower():
                agent = "Researcher Agent"
            else:
                agent = "General Planner"

            task_map.append({"task": step, "assigned_to": agent})
        return task_map

