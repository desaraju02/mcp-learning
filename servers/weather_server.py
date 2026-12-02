from mcp.server.fastmcp import FastMCP
from typing import List

mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(location:str) -> str:
    """
        Get weather for lcoation
        :param location: The location to get weather for
        :return: Weather information    
    """

    return f"Weather for {location}: Sunny, 25°C"


if __name__ == "__main__":
    mcp.run(transport="sse")