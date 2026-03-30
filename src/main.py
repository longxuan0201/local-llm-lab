import time
from agent.agent import SimpleAgent
from src.inference.qwen_runner import QwenRunner
from configs.model_config import MODEL_NAME, DTYPE, GEN_CONFIG


def main():
    runner = QwenRunner(MODEL_NAME, DTYPE)

    prompt = "你是一个AI架构师，请解释未来AI基础设施的发展趋势："

    result = runner.generate(prompt, GEN_CONFIG)

    print("\n===== OUTPUT =====\n")
    print(result)

def performance_test():
    start = time.time()
    runner = QwenRunner(MODEL_NAME, DTYPE)
    prompt = "你是一个AI架构师，请解释未来AI基础设施的发展趋势："
    results = runner.generate(
        prompt,
        GEN_CONFIG
    )
    end = time.time()
    print(f"\n[PERF] time: {end - start:.2f}s")
    print(f"[PERF] tokens/s: {200 / (end - start):.2f}")
    print(results)

def agent_test():
    runner = QwenRunner("Qwen/Qwen2.5-7B-Instruct", "bfloat16")
    agent = SimpleAgent(runner)

    print(agent.run("What is 456 * 456?"))
    print(agent.run("What is the weather in Tokyo?"))

def agent_multi_test():
    runner = QwenRunner("Qwen/Qwen2.5-7B-Instruct", "bfloat16")
    agent = SimpleAgent(runner)

    print("=== TEST 1 ===")
    print(agent.run("What is 456 * 456?"))

    print("\n=== TEST 2 ===")
    print(agent.run("What is the weather in Tokyo?"))

    print("\n=== TEST 3 ===")
    print(agent.run("What is the weather in Tokyo and Beijing, and what is the sum of their temperatures?"))

if __name__ == "__main__":
    agent_multi_test()
    # main()