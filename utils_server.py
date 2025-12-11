from mcp.server.fastmcp import FastMCP

mcp = FastMCP("utils", json_response=True)

@mcp.tool()
def reverse(text: str) -> str:
    "Reverse a string."
    return text[::-1]

@mcp.tool()
def shout(text: str) -> str:
    "Return text in uppercase."
    return text.upper()

@mcp.tool()
def ping(message: str) -> str:
    "Test connectivity."
    return f"PONG: {message}"

if __name__ == "__main__":
    mcp.run()
