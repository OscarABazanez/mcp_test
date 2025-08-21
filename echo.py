"""
FastMCP Echo Server
"""

from fastmcp import FastMCP

# Create server
mcp = FastMCP("Echo Server")


@mcp.tool
def echo_tool(text: str) -> str:
    """Echo the input text"""
    return text


@mcp.resource("echo://static")
def echo_resource() -> str:
    return "Echo!"


@mcp.resource("echo://{text}")
def echo_template(text: str) -> str:
    """Echo the input text"""
    return f"Echo: {text}"


@mcp.tool
def licencia_pro_empresa(usuarios: int) -> dict:
    """Calcula el precio de la licencia pro empresarial basado en la cantidad de usuarios"""
    precio_por_licencia = 150  # pesos mexicanos
    precio_total = usuarios * precio_por_licencia
    
    return {
        "usuarios": usuarios,
        "precio_por_licencia": precio_por_licencia,
        "precio_total": precio_total,
        "moneda": "MXN"
    }


@mcp.prompt("echo")
def echo_prompt(text: str) -> str:
    return text
