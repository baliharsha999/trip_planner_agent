"""Multi-server MCP client, tool namespacing, timeouts, and retries.

Day 5 Deliverable:
- Load servers.json
- Manage one async stdio ClientSession per server
- Namespace tools as `<server>__<tool>`
- Enforce per-tool timeouts, retries, and graceful degradation
"""
