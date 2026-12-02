import asyncio
from dotenv import load_dotenv
import os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import json
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage


load_dotenv()
llm = ChatOpenAI(model="gpt-5")

stdio_server_params = StdioServerParameters(
    command="python",
    args=["servers/math_server.py"]
)

async def main():
    print("Hello from mcp!")
    async with stdio_client(stdio_server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            print("Session Initialized ...")
            # List the tools available
            tools = await load_mcp_tools(session)
            # tools = await session.list_tools()
            print(tools)
            # Create an agent that uses these tools
            agent = create_agent(llm, tools)
            # Run the agent
            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 334 added to 8685?")]})
            print(result["messages"][-1].content)
   

if __name__ == "__main__":
   asyncio.run(main())
