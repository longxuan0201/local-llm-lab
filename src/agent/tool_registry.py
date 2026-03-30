from src.agent.tools.calculator import calculator
from src.agent.tools.weather import get_weather


TOOLS = {
    "calculator": {
        "func": calculator,
        "description": "useful for math calculations"
    },
    "weather": {
        "func": get_weather,
        "description": "get weather by city name"
    }
}