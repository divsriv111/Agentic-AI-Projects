from mcp_client import (
    connect,
    disconnect,
    discover_tools,
    execute_tool
)
import asyncio
from openai import OpenAI
from dotenv import load_dotenv
import os
from pprint import pprint

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    api_key=os.getenv("API_KEY")
)


# Build Tool Descriptions
def build_tool_descriptions(tools):

    descriptions = ""
    for tool in tools:
        descriptions += f"""
Tool:
{tool.name}

Description:
{tool.description}
----------------------------
"""

    return descriptions


def planner(user_request, tools):
    tool_descriptions = build_tool_descriptions(tools)

    ### Then create a prompt by combining user input and Tool Descriptionand Give this prompt to LLM. ###
    prompt = f"""
You are an AI Planner.

Available Tools

{tool_descriptions}

Instructions

1. Select the best tool.
2. Reply ONLY with the tool name.
3. Do not explain.

User Request

{user_request}
"""
    # Give this prompt to LLM
    response = client.chat.completions.create(
        model=os.getenv("MODEL") or 'gpt-6-luna',
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # LLM returns the tool name
    tool_name = response.choices[0].message.content or ''
    return tool_name.strip()


def generate_response(user_request, tool_result):

    prompt = f"""
The user asked:
{user_request}

The tool returned:
{tool_result}

Respond directly to the user in a natural, conversational way.

Use the tool result as the factual source.
Transform raw tool output into a human-friendly answer.
Do not simply copy raw values when a natural sentence would be better.
Do not add information that is not needed to answer the request.
Do not mention tools, internal processing, planning, or reasoning.
Keep the response concise.
"""

    response = client.chat.completions.create(
        model=os.getenv("MODEL") or 'gpt-6-luna',
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


async def main():
    # Step 1: Connect to the MCP Server.
    client = await connect()

    # Step 2: Discover all available tools.
    tools = await discover_tools(client)

    print()
    print("Available Tools")
    print("----------------")

    for tool in tools:
        print(f"Tool name: {tool.name}, description: {tool.description}")
    print()

    # Step 3: Planner: Take the User Input (Question).
    user_request = input("User : ")

    # Step 4: Create Tool Descriptions for each tool.
    # Then create a prompt by combining user input and Tool Description and Give this prompt to LLM.
    tool_name = planner(
        user_request,
        tools
    )

    print()
    print("Planner Selected:", tool_name)

    # Step 5.	Execute the selected tool.
    tool_result = await execute_tool(client, tool_name)

    # Step 6. Generate a natural language response.
    final_answer = generate_response(user_request, tool_result)

    print()
    print(final_answer)
    await disconnect(
        client
    )

if __name__ == "__main__":
    asyncio.run(main())
