"""Solution for Task 4: Wire Up the Agent Loop"""

import anthropic
import json

client = anthropic.Anthropic()

tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city. Returns temperature in Celsius and a short description.",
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
    }
]


def get_weather(city: str) -> dict:
    """Simulate a weather API call."""
    fake_weather = {
        "helsinki": {"temp_c": 4, "condition": "Cloudy with light rain"},
        "tokyo": {"temp_c": 22, "condition": "Sunny and warm"},
        "london": {"temp_c": 11, "condition": "Overcast"},
        "new york": {"temp_c": 15, "condition": "Partly cloudy"},
    }
    city_lower = city.lower()
    if city_lower in fake_weather:
        return fake_weather[city_lower]
    else:
        return {"temp_c": 20, "condition": f"Nice weather in {city}"}


def run_tool(tool_name: str, tool_input: dict) -> str:
    """Execute a tool by name and return the result as a string."""
    if tool_name == "get_weather":
        result = get_weather(tool_input["city"])
        return json.dumps(result)
    else:
        return json.dumps({"error": f"Unknown tool: {tool_name}"})


def agent(user_message: str) -> str:
    """Run the full agent loop."""
    print(f"\n👤 User: {user_message}")

    messages = [{"role": "user", "content": user_message}]

    # Step 1: Send to Claude with tools
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    # Step 2: Process the response
    for block in response.content:
        if block.type == "text":
            # Claude responded directly — no tool needed
            return block.text

        elif block.type == "tool_use":
            # Claude wants to call a tool
            print(f"🔧 Claude calls: {block.name}({json.dumps(block.input)})")

            # Execute the tool
            result = run_tool(block.name, block.input)
            print(f"📦 Result: {result}")

            # Send the result back to Claude
            messages.append({"role": "assistant", "content": response.content})
            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                }]
            })

            # Step 3: Get Claude's final answer
            final_response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                tools=tools,
                messages=messages,
            )

            for final_block in final_response.content:
                if final_block.type == "text":
                    return final_block.text

    return "(No response)"


if __name__ == "__main__":
    result = agent("What's the weather like in Helsinki right now?")
    print(f"\n🤖 Final answer: {result}")

    print("\n" + "=" * 60)

    result = agent("Tell me a joke")
    print(f"\n🤖 Final answer: {result}")
