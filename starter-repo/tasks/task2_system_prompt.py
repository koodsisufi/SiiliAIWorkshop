"""
==========================================================
 TASK 2: System Prompts — Give Claude a Personality
==========================================================

Goal: Use a system prompt to control Claude's behavior.

The system prompt is like giving Claude a job description.
It shapes HOW Claude responds, not just WHAT it knows.

Instructions:
  1. Add a system prompt that defines Claude's role
  2. Send a user message and see how the persona affects the response
  3. Experiment with different personas

Run: python tasks/task2_system_prompt.py
==========================================================
"""

import anthropic

client = anthropic.Anthropic()

# TODO: Write a system prompt that gives Claude a specific persona.
# 
# Examples to try:
#   "You are a Finnish travel guide who always recommends sauna."
#   "You are a sarcastic code reviewer who uses movie references."
#   "You are a pirate chef who explains recipes in nautical terms."
#   "You are a senior software architect at a Fortune 500 company."
#
# Be specific! The more detail you give, the better Claude performs.

SYSTEM_PROMPT = """
TODO: Write your system prompt here
"""

# Send a message with the system prompt
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    system=SYSTEM_PROMPT,                # <-- This is new!
    messages=[
        {"role": "user", "content": "What should I do in Helsinki today?"}
    ]
)

print(message.content[0].text)


"""
==========================================================
 ✅ DONE? Try these:

 - Create 3 different personas and compare their answers
   to the same question
 - Try a system prompt for a specific task:
   "You are a JSON generator. Always respond with valid JSON only."
 - Ask Claude "What are you?" — does it stay in character?
 - Try a multi-line system prompt with rules and constraints
==========================================================
"""
