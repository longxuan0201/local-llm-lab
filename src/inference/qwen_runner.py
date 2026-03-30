from typing import List
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


class QwenRunner:

    def __init__(self, model_name: str, dtype: str):
        self.model_name = model_name
        self.dtype = dtype

        print(f"[INFO] Loading model: {model_name}")

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        if dtype == "bfloat16":
            final_dtype = torch.bfloat16
        elif dtype == "float16":
            final_dtype = torch.float16
        elif dtype == "float32":
            final_dtype = torch.float32
        else:
            raise ValueError(f"Invalid dtype: {dtype}")

        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            dtype=final_dtype,
            device_map="auto"
        )

    def generate(self, prompt: str, gen_config: dict) -> str:
        inputs = self.tokenizer(prompt, return_tensors="pt").to("cuda")

        outputs = self.model.generate(
            **inputs,
            **gen_config
        )

        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    def chat(self, messages: List[dict[str, str]], gen_config: dict) -> str:
        text = self.tokenizer.apply_chat_template(
            messages, 
            tokenize=False, 
            add_generation_prompt=True
            )

        inputs = self.tokenizer(text, return_tensors="pt").to("cuda")

        outputs = self.model.generate(
            **inputs,
            **gen_config
        )
        input_length = inputs.input_ids.shape[1]
        generated_ids = outputs[0][input_length:]   # skip the input tokens
        generated_text = self.tokenizer.decode(generated_ids, skip_special_tokens=True)
        return generated_text