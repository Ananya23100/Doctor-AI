
import json

from backend.mcp.server import MCP_TOOLS
from backend.mcp.llm_tools import get_llm_tools
from backend.memory import SESSION_MEMORY

import os
from openai import OpenAI
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


def llm_agent(user_prompt: str):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a medical appointment assistant. "
                "Use tools when needed. "
                "Maintain context from previous conversation."
            )
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=get_llm_tools(),
        tool_choice="auto"
    )

    message = response.choices[0].message

    # 🧠 If LLM decided to call a tool
    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        result = MCP_TOOLS[tool_name]["handler"](**args)

        return {
            "tool_used": tool_name,
            "result": result
        }

    # Otherwise normal reply
    return {
        "message": message.content
    }
