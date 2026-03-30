MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"

DTYPE = "bfloat16"

GEN_CONFIG = {
    "max_new_tokens": 2000,
    "temperature": 0.7,
    "top_p": 0.9,
    "do_sample": True,
}