import json
from groq import Groq
from agent import execute_tool
from tools import tool_input

client = Groq()

SYSTEM_PROMPT = """You are a market research agent. When given a topic:
1. Search Reddit to find relevant posts
2. Pick the 2-3 most interesting posts and get their comments
3. Identify the top pain points people mention
4. Generate 3-5 startup/product ideas that solve those pain points

Be thorough — don't just search once. Dig into the comments."""

def run_agent(topic: str):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Research this topic on Reddit and find pain points + ideas: {topic}"}
    ]

    while True:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            max_tokens=1000,
            messages=messages,
            tools=tool_input
        )

        message = response.choices[0].message
        messages.append(message)

        if response.choices[0].finish_reason == "tool_calls":
            for tool_call in message.tool_calls:
                name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)
                print(f"Agent calling: {name}, {args}")
                result = execute_tool(name, args)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        else:
            print(message.content)
            break


run_agent("Indian Pulses Export")
