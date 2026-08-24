"""Web3ID Intelligence MCP Server.

Exposes market-intelligence endpoints (backed by the web3id.xyz x402 API) as
MCP tools for AI agents. 4 endpoints are free; the rest micropay-per-call in
USDC on Base L2.

Run:
    python -m web3id_mcp
or after install:
    web3id-mcp
"""
from .server import mcp


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
