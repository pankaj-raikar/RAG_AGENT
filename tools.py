from datetime import datetime

import requests


def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_city_weather(city: str):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url)
    return response.text


def get_user_city():
    return "Bengaluru"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Return the current date and time as a formated string.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Return the current weather for a given city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_user_city",
            "description": "Return the city of the user. useful for getting the weather of the user's city.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

FUNCTIONS_NAME_TO_FUNCTION = {
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_user_city": get_user_city,
}
