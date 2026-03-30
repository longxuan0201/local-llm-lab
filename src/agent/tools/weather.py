import json


FAKE_WEATHER = {
    "Tokyo": {"condition": "sunny", "temperature_c": 25},
    "Beijing": {"condition": "cloudy", "temperature_c": 18},
    "Shanghai": {"condition": "rainy", "temperature_c": 22},
}


def get_weather(city: str) -> str:
    data = FAKE_WEATHER.get(
        city,
        {"condition": "unknown", "temperature_c": 20}
    )

    return json.dumps(
        {
            "city": city,
            "condition": data["condition"],
            "temperature_c": data["temperature_c"],
        },
        ensure_ascii=False
    )