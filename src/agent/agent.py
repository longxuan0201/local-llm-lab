import json
from typing import Any, Dict, List

from src.agent.tool_registry import TOOLS


class SimpleAgent:
    def __init__(self, llm_runner):
        self.llm = llm_runner

    def run(self, user_input: str) -> str:
        messages: List[Dict[str, str]] = [
            {
                "role": "system",
                "content": self._build_system_prompt()
            },
            {
                "role": "user",
                "content": user_input
            }
        ]

        for step in range(8):
            response = self.llm.chat(
                messages,
                {
                    "max_new_tokens": 300,
                    "do_sample": False
                }
            )

            print(f"[LLM RAW][STEP {step + 1}]", response)

            data = self._safe_parse_json(response)
            if data is None:
                return "[ERROR] invalid JSON from LLM"

            if "tool_call" in data:
                tool_call = data["tool_call"]

                if not isinstance(tool_call, dict):
                    return "[ERROR] invalid tool_call format"

                tool_name = tool_call.get("name")
                tool_args = tool_call.get("arguments", {})

                if tool_name not in TOOLS:
                    return f"[ERROR] invalid tool name: {tool_name}. Available tools: {list(TOOLS.keys())}"

                if not isinstance(tool_args, dict):
                    return "[ERROR] tool arguments must be an object"

                try:
                    tool_result = TOOLS[tool_name]["func"](**tool_args)
                except Exception as e:
                    return f"[ERROR] tool execution failed: {e}"

                messages.append({
                    "role": "assistant",
                    "content": json.dumps(data, ensure_ascii=False)
                })

                messages.append({
                    "role": "user",
                    "content": (
                        "Tool result:\n"
                        f"{tool_result}\n\n"
                        "Continue solving the task. "
                        "If more tools are needed, output a new tool_call JSON only. "
                        "If the task is fully complete, output final_answer JSON only."
                    )
                })

                continue

            if "final_answer" in data:
                final_answer = data["final_answer"]
                if not isinstance(final_answer, str):
                    return "[ERROR] final_answer must be a string"
                return final_answer

            return "[ERROR] JSON must contain either 'tool_call' or 'final_answer'"

        return "[ERROR] max iterations reached"

    def _safe_parse_json(self, text: str) -> Dict[str, Any] | None:
        text = text.strip()
        try:
            return json.loads(text)
        except Exception:
            return None

    def _build_system_prompt(self) -> str:
        return """
You are an AI agent.

You MUST follow these rules:

1. Output JSON only.
2. Do not output markdown.
3. Do not output explanations outside JSON.
4. For any math task, you MUST use calculator.
5. For any weather query, you MUST use weather.
6. Do not hallucinate tool names.
7. Only use available tools.
8. You may call tools multiple times if needed.
9. If the task is not complete, continue calling tools.
10. Only output final_answer when the full task is complete.

Available tools:

1. calculator
- description: useful for math calculations
- supported arguments:
  {"expression": "123 * 456"}
  or
  {"operation": "multiply", "a": 123, "b": 456}

2. weather
- description: get weather by city name
- supported arguments:
  {"city": "Tokyo"}

Valid output format #1 (tool call):
{
  "tool_call": {
    "name": "tool_name",
    "arguments": {}
  }
}

Valid output format #2 (final answer):
{
  "final_answer": "your answer"
}

If a tool is needed, output format #1 only.
If the task is complete, output format #2 only.
"""