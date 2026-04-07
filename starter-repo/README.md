# 🤖 Building AI Agents — Workshop

**From Zero to Tool-Using Chatbot** | 3-hour hands-on workshop

Welcome! In this workshop you'll build your own AI agent that can reason about problems and use tools to solve them.

---

## 🚀 Quick Setup (5 minutes)

### 1. Prerequisites
- Python 3.10 or newer ([download](https://www.python.org/downloads/))
- A code editor (VS Code recommended)
- A terminal / command line

### 2. Clone this repo
```bash
git clone https://github.com/koodsisufi/SiiliAIWorkshop.git
cd SiiliAIWorkshop/starter-repo
```

### 3. Create a virtual environment
```bash
python -m venv venv

# Mac/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Get your API key
1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign up / log in
3. Go to **API Keys** → **Create Key**
4. Copy the key

### 6. Set your API key
```bash
# Mac/Linux:
export ANTHROPIC_API_KEY="your-key-here"

# Windows (PowerShell):
$env:ANTHROPIC_API_KEY="your-key-here"

# Windows (CMD):
set ANTHROPIC_API_KEY=your-key-here
```

### 7. Verify it works
```bash
python verify_setup.py
```

You should see: `✅ Setup complete! You're ready to build AI agents.`

---

## 📋 Workshop Tasks

Work through these in order. Each file has instructions and TODO comments.

| # | File | What you'll build | Time |
|---|------|-------------------|------|
| 1 | `tasks/task1_first_call.py` | Your first Claude API call | 5 min |
| 2 | `tasks/task2_system_prompt.py` | Give Claude a personality with system prompts | 10 min |
| 3 | `tasks/task3_define_tool.py` | Define a tool the AI can use | 10 min |
| 4 | `tasks/task4_agent_loop.py` | Wire up the full agent loop | 15 min |
| 5 | `tasks/task5_multi_tools.py` | Chain multiple tools together | 15 min |

**Finished early?** Check the stretch challenges at the bottom of each task file!

---

## 📁 Project Structure

```
ai-agents-workshop/
├── README.md              ← You are here
├── requirements.txt       ← Python dependencies
├── verify_setup.py        ← Quick setup check
├── tasks/                 ← Workshop tasks (work here!)
│   ├── task1_first_call.py
│   ├── task2_system_prompt.py
│   ├── task3_define_tool.py
│   ├── task4_agent_loop.py
│   └── task5_multi_tools.py
├── solutions/             ← Reference solutions (no peeking! 👀)
│   ├── solution1.py
│   ├── solution2.py
│   ├── solution3.py
│   ├── solution4.py
│   └── solution5.py
└── utils/
    └── helpers.py         ← Shared utilities
```

---

## 🔗 Useful Links

- [Anthropic API Docs](https://docs.anthropic.com)
- [Tool Use Guide](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [MCP Specification](https://modelcontextprotocol.io)
- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook)

---

## ❓ Troubleshooting

**"ModuleNotFoundError: No module named 'anthropic'"**
→ Make sure your virtual environment is activated and run `pip install -r requirements.txt`

**"AuthenticationError"**
→ Check that your API key is set: `echo $ANTHROPIC_API_KEY` (Mac/Linux) or `echo %ANTHROPIC_API_KEY%` (Windows)

**"RateLimitError"**
→ You're sending too many requests. Wait a few seconds and try again.

**"InsufficientBalanceError"**
→ Add credits at [console.anthropic.com/settings/billing](https://console.anthropic.com/settings/billing)
