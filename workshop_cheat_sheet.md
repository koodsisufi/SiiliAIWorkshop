# AI Agents Workshop — Cheat Sheet

Keep this open during the hands-on session!

---

## 🔧 Setup

```bash
pip install anthropic
export ANTHROPIC_API_KEY="sk-ant-..."
```

---

## 📡 Basic API Call

```python
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Your question here"}
    ]
)

print(message.content[0].text)
```

---

## 🎭 With System Prompt

```python
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    system="You are a helpful travel guide.",  # ← add this
    messages=[
        {"role": "user", "content": "What should I do?"}
    ]
)
```

---

## 🔨 Tool Definition Template

```python
tools = [
    {
        "name": "your_tool_name",
        "description": "What this tool does",
        "input_schema": {
            "type": "object",
            "properties": {
                "param1": {
                    "type": "string",          # or "number", "boolean"
                    "description": "What this param is"
                }
            },
            "required": ["param1"]
        }
    }
]
```

---

## 🔄 The Agent Loop (Complete Pattern)

```python
# 1. Send message with tools
response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    tools=tools,
    messages=messages,
)

# 2. Check if Claude wants to use a tool
for block in response.content:
    if block.type == "tool_use":
        # 3. Run the tool yourself
        result = your_function(block.input)

        # 4. Send result back to Claude
        messages.append({"role": "assistant", "content": response.content})
        messages.append({
            "role": "user",
            "content": [{
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(result)
            }]
        })

        # 5. Call Claude again for final answer
        response = client.messages.create(...)

    elif block.type == "text":
        print(block.text)  # Final answer, no tool needed
```

---

## 🔍 Key Properties

| Property | What it tells you |
|----------|-------------------|
| `response.stop_reason` | `"end_turn"` = done, `"tool_use"` = wants a tool |
| `block.type` | `"text"` = text response, `"tool_use"` = tool call |
| `block.name` | Which tool Claude wants to call |
| `block.input` | Arguments as a dict |
| `block.id` | Unique ID (needed for tool_result) |
| `message.usage` | Token counts (input/output) |

---

## ⚡ Common Parameter Types

```
"type": "string"      → text values
"type": "number"      → integers or floats
"type": "boolean"     → true/false
"type": "array"       → list of items
```

---

## 🚨 Common Errors

| Error | Fix |
|-------|-----|
| `AuthenticationError` | Check `ANTHROPIC_API_KEY` is set |
| `ModuleNotFoundError` | Run `pip install anthropic` |
| `RateLimitError` | Wait a few seconds, try again |
| `tool_use_id` mismatch | Use `block.id` from the tool_use block |

---

## 🔗 Links

- **API Docs**: docs.anthropic.com
- **Tool Use Guide**: docs.anthropic.com/en/docs/build-with-claude/tool-use/overview
- **MCP**: modelcontextprotocol.io
