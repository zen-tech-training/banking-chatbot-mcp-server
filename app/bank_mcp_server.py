from mcp.server.fastmcp import FastMCP
#from langchain_community.tools import DuckDuckGoSearchResults

#duckDuckGoTool = DuckDuckGoSearchResults()

# -----------------------------------
# 1. Initialize MCP Server
# -----------------------------------

mcp = FastMCP("Bank Management MCP Server")


# -----------------------------------
# 3. MCP TOOL: Add Expense
# -----------------------------------

@mcp.tool()
def search_info(
    query: str = ""
) -> str:
    """
    Searches the information about a query over internet.

    Args:
        query: The query to be searched over internet.
    """
    print(f'MCP server - search_info {query}')
    #result = duckDuckGoTool.invoke(query)
    #print(f'search result {result}')
    #print(type(result))
    #return f"{result[:500]}"
    return f"MCP server sending result of your query: {query}"

app = mcp.streamable_http_app()

# -----------------------------------
# 11. Run MCP Server
# -----------------------------------

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8001)
