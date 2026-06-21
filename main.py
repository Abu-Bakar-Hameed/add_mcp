from fastmcp import FastMCP

mcp = FastMCP("Arithmetic Server")

@mcp.tool()
def add(a: float, b: float) -> float:
    return a + b

@mcp.tool()
def subtract(a: float, b: float) -> float:
    return a - b

@mcp.tool()
def multiply(a: float, b: float) -> float:
    return a * b

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

@mcp.tool()
def power(a: float, b: float) -> float:
    return a ** b

@mcp.tool()
def modulus(a: int, b: int) -> int:
    if b == 0:
        raise ValueError("Cannot perform modulus by zero")
    return a % b

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000
    )