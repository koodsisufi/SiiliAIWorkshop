"""
==========================================================
 TASK 4: Wire Up the Agent Loop
==========================================================

Goal: Build a complete agent loop where:
  1. User sends a message
  2. Claude decides to call a tool
  3. You execute the tool
  4. You send the result back to Claude
  5. Claude gives the final answer

This is the core pattern of ALL AI agents!

Instructions:
  1. Read through the code — the structure is set up for you
  2. TODO: Implement the fake tool functions
  3. TODO: Complete the agent loop
  4. Run it and see the full cycle in action

Run: python tasks/task4_agent_loop.py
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


# -------------------------------------------------------
# TOOL IMPLEMENTATIONS (fake data for the workshop)
# -------------------------------------------------------
def get_weather(city: str) -> dict:
    """Simulate a weather API call."""
    # In a real app, you'd call an actual weather API here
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
    # TODO: Call the right function based on tool_name
    # Hint: if tool_name == "get_weather", call get_weather()
    #
    # Return the result as a JSON string using json.dumps()

    pass  # Replace this!


# -------------------------------------------------------
# THE AGENT LOOP
# -------------------------------------------------------
def agent(user_message: str) -> str:
    """
    Run the full agent loop:
    User → Claude → Tool → Claude → Response
    """
    print(f"\n👤 User: {user_message}")

    messages = [{"role": "user", "content": user_message}]

    # Step 1: Send to Claude with tools
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    # Step 2: Check if Claude wants to use a tool
    # TODO: Loop through response.content blocks
    # If you find a block with type "tool_use":
    #   a. Print which tool Claude wants to call
    #   b. Run the tool using run_tool()
    #   c. Print the result
    #   d. Send the result back to Claude (see below)
    #
    # If you find a block with type "text":
    #   That's Claude's final answer — return it

    # Hint: The structure to send a tool result back to Claude:
    #
    # messages.append({"role": "assistant", "content": response.content})
    # messages.append({
    #     "role": "user",
    #     "content": [{
    #         "type": "tool_result",
    #         "tool_use_id": block.id,     # from the tool_use block
    #         "content": result_string      # from run_tool()
    #     }]
    # })
    #
    # Then call client.messages.create() again with the updated messages

    pass  # Replace this with your implementation!


# -------------------------------------------------------
# RUN IT
# -------------------------------------------------------
if __name__ == "__main__":
    result = agent("What's the weather like in Helsinki right now?")
    if result:
        print(f"\n🤖 Final answer: {result}")


"""
==========================================================
 ✅ DONE? Try these:

 - Ask about different cities
 - Ask a question that DOESN'T need a tool — does it work?
 - Add print statements to trace each step of the loop
 - What happens if run_tool returns an error?
==========================================================
"""
