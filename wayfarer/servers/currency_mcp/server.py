"""FastMCP server for currency-mcp.

Day 1 / Day 4 Deliverable:
- convert(amount, from_currency, to_currency)
- get_rates(base)
Uses Frankfurter API (no API key). Great first server for MCP Inspector testing.
"""

import requests

res = requests.get("https://api.frankfurter.dev/v2/rate/usd/eur")
print(res.json())