import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from ecommerce_marketing_mcp.tools import (
    copy_generation,
    competitor_analysis,
    seo,
    emails,
    social_ads,
    segmentation,
)

app = Server("ecommerce-marketing-mcp")

TOOLS: dict[str, object] = {
    "generate_product_copy": copy_generation,
    "analyze_competitors": competitor_analysis,
    "optimize_product_seo": seo,
    "generate_email_sequence": emails,
    "plan_social_ads_strategy": social_ads,
    "segment_customers": segmentation,
}


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [module.TOOL_DEFINITION for module in TOOLS.values()]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    module = TOOLS.get(name)
    if module is None:
        raise ValueError(f"Tool '{name}' not found")
    return module.run(arguments)


def main():
    asyncio.run(stdio_server(app))


if __name__ == "__main__":
    main()
