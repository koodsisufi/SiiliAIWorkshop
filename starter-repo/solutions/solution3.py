"""Solution for Task 3: Define Your First Tool"""

import anthropic
import json

client = anthropic.Anthropic()

tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city. Returns temperature in Celsius and conditions.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city name, e.g. 'Helsinki' or 'Tokyo'"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "get_time",
        "description": "Get the current time in a specific timezone.",
        "input_schema": {
            "type": "object",
            "properties": {
                "timezone": {
                    "type": "string",
                    "description": "Timezone name, e.g. 'Europe/Helsinki', 'Asia/Tokyo'"
                }
            },
            "required": ["timezone"]
        }
    }
]

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    tools=tools,
    messages=[
        {"role": "user", "content": "What's the weather like in Helsinki?"}
    ]
)

print(f"Stop reason: {message.stop_reason}")
for block in message.content:
    if block.type == "text":
        print(f"Text: {block.text}")
    elif block.type == "tool_use":
        print(f"🔧 Tool call: {block.name}")
        print(f"   Arguments: {json.dumps(block.input, indent=2)}")
        print(f"   Tool ID:   {block.id}")
