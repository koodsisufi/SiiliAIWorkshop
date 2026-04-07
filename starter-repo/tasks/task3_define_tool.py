"""
==========================================================
 TASK 3: Define Your First Tool
==========================================================

Goal: Define a tool that Claude can use, and see Claude
      decide to call it.

A "tool" is a function you describe to Claude. Claude then
decides WHEN to call it and with WHAT arguments.

You define the tool → Claude calls it → You execute it →
You send the result back.

Instructions:
  1. Look at the get_weather tool definition (done for you)
  2. Send a message that should trigger the tool
  3. Check if Claude wants to use the tool
  4. TODO: Add your own tool!

Run: python tasks/task3_define_tool.py
==========================================================
"""

import anthropic
import json

client = anthropic.Anthropic()

# -------------------------------------------------------
# TOOL DEFINITIONS
# -------------------------------------------------------
# Tools are defined as JSON schemas. This tells Claude:
#   - What the tool does (description)
#   - What parameters it needs (input_schema)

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
    # TODO: Add a second tool here!
    # Ideas:
    #   - "get_time" — returns the current time for a timezone
    #   - "translate" — translates text to another language
    #   - "calculate" — evaluates a math expression
    #   - "search_menu" — searches a restaurant menu
    #
    # Follow the same structure as get_weather above.
]


# -------------------------------------------------------
# Send a message that should trigger a tool call
# -------------------------------------------------------
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    tools=tools,                          # <-- Pass tools here!
    messages=[
        {"role": "user", "content": "What's the weather like in Helsinki?"}
    ]
)

# -------------------------------------------------------
# Check what Claude wants to do
# -------------------------------------------------------
print("Claude's response:")
print(f"  Stop reason: {message.stop_reason}")
# If stop_reason is "tool_use", Claude wants to call a tool!

for block in message.content:
    if block.type == "text":
        print(f"  Text: {block.text}")
    elif block.type == "tool_use":
        print(f"  🔧 Tool call: {block.name}")
        print(f"     Arguments: {json.dumps(block.input, indent=2)}")
        print(f"     Tool ID:   {block.id}")


"""
==========================================================
 ✅ DONE? Try these:

 - Change the user message to something that should NOT
   trigger a tool (e.g. "Tell me a joke") — what happens?
 - Add a second tool and ask a question that could use either
 - Try asking something ambiguous — which tool does Claude pick?
 - Make the description vague — does Claude still pick correctly?
==========================================================
"""
