"""
Shared utilities for the workshop tasks.
"""

import json


def print_response(message):
    """Pretty-print a Claude API response."""
    for block in message.content:
        if block.type == "text":
            print(f"\n🤖 Claude: {block.text}")
        elif block.type == "tool_use":
            print(f"\n🔧 Tool call: {block.name}({json.dumps(block.input, indent=2)})")


def print_tool_result(name, result):
    """Pretty-print a tool execution result."""
    print(f"\n📦 {name} returned: {json.dumps(result, indent=2)}")


def print_separator():
    """Print a visual separator."""
    print("\n" + "=" * 60 + "\n")
