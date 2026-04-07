"""
==========================================================
 TASK 5: Chain Multiple Tools
==========================================================

Goal: Give Claude multiple tools and watch it chain them
      together to answer complex questions.

This is where it gets powerful — Claude decides which tools
to call and in what order, without you programming the logic.

Example: "What should I wear in Tokyo?"
  → Claude calls get_weather("Tokyo")     → 25°C
  → Claude calls get_clothing_advice(25)  → "Light layers"
  → Claude combines both into a response

Instructions:
  1. The agent loop from Task 4 is already built for you
  2. TODO: Add 1-2 new tools (definition + implementation)
  3. TODO: Update run_tool() to handle the new tools
  4. Ask questions that require multiple tools!

Run: python tasks/task5_multi_tools.py
==========================================================
"""

import anthropic
import json

client = anthropic.Anthropic()


# -------------------------------------------------------
# TOOL DEFINITIONS
# -------------------------------------------------------
tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city. Returns temperature in Celsius and conditions.",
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
    # TODO: Add a get_clothing_advice tool
    # It should take a temperature (number) and return clothing advice
    #
    # {
    #     "name": "get_clothing_advice",
    #     "description": "...",
    #     "input_schema": {
    #         "type": "object",
    #         "properties": {
    #             "temp_celsius": {
    #                 "type": "number",
    #                 "description": "Temperature in Celsius"
    #             }
    #         },
    #         "required": ["temp_celsius"]
    #     }
    # },

    # TODO (Stretch): Add another tool! Ideas:
    #   - "get_local_events" — returns events happening in a city
    #   - "convert_currency" — converts between currencies
    #   - "get_restaurant" — recommends a restaurant by cuisine type
    #   - "calculate" — evaluates a math expression
]


# -------------------------------------------------------
# TOOL IMPLEMENTATIONS
# -------------------------------------------------------
def get_weather(city: str) -> dict:
    """Simulate a weather API call."""
    fake_weather = {
        "helsinki": {"temp_c": 4, "condition": "Cloudy with light rain", "wind_kmh": 15},
        "tokyo": {"temp_c": 25, "condition": "Sunny and warm", "wind_kmh": 8},
        "london": {"temp_c": 11, "condition": "Overcast", "wind_kmh": 20},
        "new york": {"temp_c": 15, "condition": "Partly cloudy", "wind_kmh": 12},
        "dubai": {"temp_c": 38, "condition": "Hot and sunny", "wind_kmh": 5},
    }
    return fake_weather.get(city.lower(), {"temp_c": 20, "condition": f"Nice in {city}", "wind_kmh": 10})


def get_clothing_advice(temp_celsius: float) -> dict:
    """Return clothing advice based on temperature."""
    # TODO: Implement this!
    # Return a dict with "advice" and "items" keys.
    #
    # Example logic:
    #   Below 5°C  → Heavy winter gear
    #   5-15°C     → Warm layers, jacket
    #   15-25°C    → Light layers
    #   Above 25°C → Light summer clothes
    #
    # Example return: {"advice": "Dress warmly!", "items": ["winter jacket", "scarf", "gloves"]}

    pass  # Replace this!


# TODO: Add implementations for any other tools you defined above


def run_tool(tool_name: str, tool_input: dict) -> str:
    """Execute a tool and return the result as a JSON string."""
    if tool_name == "get_weather":
        result = get_weather(tool_input["city"])
    elif tool_name == "get_clothing_advice":
        result = get_clothing_advice(tool_input["temp_celsius"])
    # TODO: Add elif branches for any new tools you added
    else:
        result = {"error": f"Unknown tool: {tool_name}"}

    return json.dumps(result)


# -------------------------------------------------------
# THE AGENT LOOP (complete version from Task 4)
# -------------------------------------------------------
def agent(user_message: str) -> str:
    """Full agent loop with multi-tool support."""
    print(f"\n{'='*60}")
    print(f"👤 User: {user_message}")
    print(f"{'='*60}")

    messages = [{"role": "user", "content": user_message}]

    # Keep looping until Claude gives a final text response
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        # Check if we're done (no more tool calls)
        if response.stop_reason == "end_turn":
            # Extract final text
            for block in response.content:
                if block.type == "text":
                    return block.text
            return "(No text response)"

        # Process tool calls
        for block in response.content:
            if block.type == "tool_use":
                print(f"\n🔧 Claude calls: {block.name}({json.dumps(block.input)})")

                # Execute the tool
                result = run_tool(block.name, block.input)
                print(f"📦 Result: {result}")

                # Send tool result back to Claude
                messages.append({"role": "assistant", "content": response.content})
                messages.append({
                    "role": "user",
                    "content": [{
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }]
                })
                break  # Process one tool at a time


# -------------------------------------------------------
# RUN IT — Try different questions!
# -------------------------------------------------------
if __name__ == "__main__":
    # This should trigger MULTIPLE tool calls in sequence:
    questions = [
        "What should I wear in Tokyo today?",
        # "What should I wear in Helsinki vs Dubai?",
        # "I'm going to London — weather and outfit suggestions?",
    ]

    for q in questions:
        result = agent(q)
        print(f"\n🤖 Claude: {result}\n")


"""
==========================================================
 ✅ STRETCH CHALLENGES:

 1. Add a "calculate" tool and ask: "If it's 25°C in Tokyo,
    what is that in Fahrenheit?"

 2. Add error handling: what if a tool throws an exception?
    Wrap run_tool() in try/except and send an error message
    back to Claude.

 3. Make it interactive! Add an input() loop so you can
    chat with your agent:
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        result = agent(user_input)
        print(f"Agent: {result}")

 4. Add a system prompt to your agent — make it a travel
    assistant that always considers weather, culture, and
    local cuisine.

 5. Track token usage: print message.usage after each API
    call to see how many tokens you're using.
==========================================================
"""
