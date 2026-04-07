"""Solution for Task 5: Chain Multiple Tools"""

import anthropic
import json

client = anthropic.Anthropic()

tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city. Returns temperature in Celsius, conditions, and wind speed.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city name"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "get_clothing_advice",
        "description": "Get clothing recommendations based on temperature. Returns advice and a list of items to wear.",
        "input_schema": {
            "type": "object",
            "properties": {
                "temp_celsius": {
                    "type": "number",
                    "description": "Temperature in Celsius"
                }
            },
            "required": ["temp_celsius"]
        }
    },
    {
        "name": "calculate",
        "description": "Evaluate a math expression. Supports +, -, *, /, parentheses.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Math expression to evaluate, e.g. '(25 * 9/5) + 32'"
                }
            },
            "required": ["expression"]
        }
    }
]


def get_weather(city: str) -> dict:
    fake_weather = {
        "helsinki": {"temp_c": 4, "condition": "Cloudy with light rain", "wind_kmh": 15},
        "tokyo": {"temp_c": 25, "condition": "Sunny and warm", "wind_kmh": 8},
        "london": {"temp_c": 11, "condition": "Overcast", "wind_kmh": 20},
        "new york": {"temp_c": 15, "condition": "Partly cloudy", "wind_kmh": 12},
        "dubai": {"temp_c": 38, "condition": "Hot and sunny", "wind_kmh": 5},
    }
    return fake_weather.get(city.lower(), {"temp_c": 20, "condition": f"Nice in {city}", "wind_kmh": 10})


def get_clothing_advice(temp_celsius: float) -> dict:
    if temp_celsius < 5:
        return {"advice": "Bundle up! It's freezing.", "items": ["heavy winter jacket", "thermal layers", "scarf", "gloves", "warm hat", "winter boots"]}
    elif temp_celsius < 15:
        return {"advice": "Cool weather — layer up.", "items": ["warm jacket", "sweater", "long pants", "closed shoes"]}
    elif temp_celsius < 25:
        return {"advice": "Pleasant temperature — light layers.", "items": ["light jacket or hoodie", "t-shirt", "jeans or chinos", "sneakers"]}
    else:
        return {"advice": "Hot weather — dress light!", "items": ["t-shirt or tank top", "shorts or light pants", "sandals", "sunglasses", "sunscreen"]}


def calculate(expression: str) -> dict:
    try:
        # Only allow safe math operations
        allowed = set("0123456789+-*/.() ")
        if all(c in allowed for c in expression):
            result = eval(expression)
            return {"expression": expression, "result": round(result, 2)}
        else:
            return {"error": "Invalid characters in expression"}
    except Exception as e:
        return {"error": str(e)}


def run_tool(tool_name: str, tool_input: dict) -> str:
    try:
        if tool_name == "get_weather":
            result = get_weather(tool_input["city"])
        elif tool_name == "get_clothing_advice":
            result = get_clothing_advice(tool_input["temp_celsius"])
        elif tool_name == "calculate":
            result = calculate(tool_input["expression"])
        else:
            result = {"error": f"Unknown tool: {tool_name}"}
    except Exception as e:
        result = {"error": f"Tool execution failed: {str(e)}"}

    return json.dumps(result)


def agent(user_message: str) -> str:
    """Full agent loop with multi-tool support."""
    print(f"\n{'='*60}")
    print(f"👤 User: {user_message}")
    print(f"{'='*60}")

    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            for block in response.content:
                if block.type == "text":
                    return block.text
            return "(No text response)"

        for block in response.content:
            if block.type == "tool_use":
                print(f"\n🔧 Claude calls: {block.name}({json.dumps(block.input)})")
                result = run_tool(block.name, block.input)
                print(f"📦 Result: {result}")

                messages.append({"role": "assistant", "content": response.content})
                messages.append({
                    "role": "user",
                    "content": [{
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }]
                })
                break


if __name__ == "__main__":
    # Test with different questions
    questions = [
        "What should I wear in Tokyo today?",
        "What's 25°C in Fahrenheit?",
        "Compare the weather in Helsinki and Dubai — what should I pack for each?",
    ]

    for q in questions:
        result = agent(q)
        print(f"\n🤖 Claude: {result}\n")
