"""
==========================================================
 TASK 1: Your First Claude API Call
==========================================================

Goal: Send a message to Claude and print the response.

This is the foundation — everything else builds on this.

Instructions:
  1. Create an Anthropic client
  2. Send a message using client.messages.create()
  3. Print the response text

Run: python tasks/task1_first_call.py
==========================================================
"""

import anthropic

# Step 1: Create the client
# The client automatically uses your ANTHROPIC_API_KEY environment variable
client = anthropic.Anthropic()

# Step 2: Send a message to Claude
# TODO: Fill in the parameters
message = client.messages.create(
    model="claude-sonnet-4-20250514",   # The model to use
    max_tokens=1024,                     # Max response length
    messages=[
        # TODO: Add a message with role "user" and your question as "content"
        # Example: {"role": "user", "content": "Your question here"}
    ]
)

# Step 3: Print the response
# Claude's response is in message.content — it's a list of content blocks
# The text is in the first block's .text attribute
print(message.content[0].text)


"""
==========================================================
 ✅ DONE? Try these:
 
 - Change the question and see how Claude responds
 - Ask Claude to respond in Finnish
 - Ask Claude to explain something technical
 - Try changing max_tokens to 50 — what happens?
==========================================================
"""
