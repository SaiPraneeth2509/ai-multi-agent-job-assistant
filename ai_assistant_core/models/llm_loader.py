from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
import torch

class LocalLLM:
    def __init__(self, model_id="microsoft/phi-2"):
        self.model_id = model_id
        self.tokenizer = AutoTokenizer.from_pretrained(model_id)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_id,
            device_map="auto",
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
        )
        self.pipeline = pipeline(
            "text-generation",
            model=self.model,
            tokenizer=self.tokenizer
        )

    def generate(self, prompt: str, max_tokens: int = 200):
        result = self.pipeline(prompt, max_new_tokens=max_tokens, do_sample=True)
        return result[0]['generated_text']
