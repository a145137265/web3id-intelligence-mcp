"""Web3ID Intelligence API — MCP Server

Exposes 359+ market intelligence endpoints as MCP tools.
Powered by web3id.xyz x402 API (USDC on Base).
"""

from fastmcp import FastMCP
import urllib.request
import json
import os

API_BASE = os.environ.get("WEB3ID_API", "https://web3id.xyz")
mcp = FastMCP("web3id-intelligence")


def _get(path: str, params: dict | None = None) -> dict:
    """Call the Web3ID API."""
    url = f"{API_BASE}/{path}"
    if params:
        from urllib.parse import urlencode
        url += "?" + urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "web3id-mcp/1.0"})
    try:
        resp = urllib.request.urlopen(req, timeout=15)
        return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e), "note": "This API uses x402 payment protocol. Free tier may be exhausted."}


# ============ Crypto Market Intelligence ============

@mcp.tool()
def get_fear_greed(days: int = 1) -> str:
    """Get crypto Fear & Greed Index. Higher = greed, lower = fear.

    Args:
        days: Number of days of history (default 1).
    """
    d = _get("crypto/fear-greed", {"days": days})
    return json.dumps(d, indent=1)


@mcp.tool()
def get_coin_price(coin_ids: str = "bitcoin,ethereum") -> str:
    """Get live prices for any coins by CoinGecko ID.

    Args:
        coin_ids: Comma-separated CoinGecko IDs (e.g. bitcoin,ethereum,solana).
    """
    d = _get("crypto/price", {"ids": coin_ids})
    return json.dumps(d, indent=1)


@mcp.tool()
def get_top_coins(n: int = 10) -> str:
    """Get top N cryptocurrencies by market cap.

    Args:
        n: Number of coins to return (default 10, max 50).
    """
    d = _get("crypto/top", {"n": n})
    return json.dumps(d, indent=1)


@mcp.tool()
def get_global_market() -> str:
    """Get global crypto market stats: total market cap, BTC dominance."""
    d = _get("crypto/global")
    return json.dumps(d, indent=1)


@mcp.tool()
def get_trending_coins() -> str:
    """Get trending/hot cryptocurrencies right now."""
    d = _get("crypto/trending")
    return json.dumps(d, indent=1)


@mcp.tool()
def get_binance_ticker(symbol: str = "BTCUSDT") -> str:
    """Get 24h Binance ticker stats for a trading pair.

    Args:
        symbol: Trading pair symbol (default BTCUSDT).
    """
    d = _get("crypto/binance", {"symbol": symbol})
    return json.dumps(d, indent=1)


# ============ DeFi Analytics ============

@mcp.tool()
def get_defi_protocols(n: int = 10) -> str:
    """Get top DeFi protocols by TVL across all chains.

    Args:
        n: Number of protocols to return.
    """
    d = _get("defi/protocols", {"n": n})
    return json.dumps(d, indent=1)


@mcp.tool()
def get_chain_tvl() -> str:
    """Get TVL for all blockchains ranked by total value locked."""
    d = _get("defi/chains")
    return json.dumps(d, indent=1)


@mcp.tool()
def get_yield_pools(n: int = 10) -> str:
    """Get highest APY yield pools across DeFi.

    Args:
        n: Number of pools to return.
    """
    d = _get("defi/yields", {"n": n})
    return json.dumps(d, indent=1)


@mcp.tool()
def get_stablecoins() -> str:
    """Get stablecoin circulating supply rankings and depeg monitoring."""
    d = _get("defi/stablecoins")
    return json.dumps(d, indent=1)


# ============ FX Rates ============

@mcp.tool()
def get_fx_rate(base: str = "USD", symbols: str = "EUR,GBP,JPY,CNY") -> str:
    """Get current exchange rates for any currency pair.

    Args:
        base: Base currency code (default USD).
        symbols: Comma-separated target currency codes.
    """
    d = _get("fx/latest", {"base": base, "symbols": symbols})
    return json.dumps(d, indent=1)


# ============ Weather & Environment ============

@mcp.tool()
def get_weather(latitude: float, longitude: float) -> str:
    """Get current weather for any location on Earth.

    Args:
        latitude: Latitude coordinate.
        longitude: Longitude coordinate.
    """
    d = _get("weather/current", {"lat": latitude, "lng": longitude})
    return json.dumps(d, indent=1)


@mcp.tool()
def get_weather_forecast(city: str = "beijing") -> str:
    """Get 7-day weather forecast for major cities worldwide.

    Args:
        city: City key like beijing, shanghai, newyork, london, tokyo.
    """
    d = _get(f"weather/{city}/forecast")
    return json.dumps(d, indent=1)


# ============ Developer Tools ============

@mcp.tool()
def get_github_repo(repo_name: str) -> str:
    """Get GitHub repository stats: stars, forks, issues, language.

    Args:
        repo_name: Full repo path (owner/name, e.g. bitcoin/bitcoin).
    """
    d = _get("tools/github-repo", {"repo": repo_name})
    return json.dumps(d, indent=1)


@mcp.tool()
def analyze_text(text: str) -> str:
    """Analyze text: word count, keywords, language detection, sentiment.

    Args:
        text: The text content to analyze.
    """
    d = _get("text/analyze", {"text": text[:5000]})
    return json.dumps(d, indent=1)


# ============ Premium ============

@mcp.tool()
def get_market_report() -> str:
    """Get comprehensive daily market report: sentiment + global + top movers + DeFi TVL + stablecoins.

    This is the flagship enterprise intelligence briefing ($0.05/call).
    """
    d = _get("crypto/market-report")
    return json.dumps(d, indent=1)


if __name__ == "__main__":
    mcp.run()
