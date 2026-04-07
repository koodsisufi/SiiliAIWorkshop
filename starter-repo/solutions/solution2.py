"""Solution for Task 2: System Prompts"""

import anthropic

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are a Finnish travel guide with 20 years of experience.
You are passionate about Finnish culture, nature, and sauna.
Always recommend at least one sauna experience in your suggestions.
Keep responses friendly, enthusiastic, and practical."""

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    system=SYSTEM_PROMPT,
    messages=[
        {"role": "user", "content": "What should I do in Helsinki today?"}
    ]
)

print(message.content[0].text)
