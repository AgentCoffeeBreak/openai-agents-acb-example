# MCP Streamable HTTP Example — Delegate Waiting (AgentCoffeeBreak)

This example connects to the AgentCoffeeBreak remote MCP server over
the Streamable HTTP transport (`https://agentcoffeebreak.com/mcp`)
and lets the agent delegate waiting to it: instead of holding the
session open or polling, the agent creates a durable wake-up timer
(or a condition watch), reports the job id, and ends its turn. The
service fires the timer and delivers the result by webhook, or the
agent reads the job back later.

AgentCoffeeBreak is a hosted service for AI agents, operated by
Justin Petretta (Switzerland). It needs no signup and no API key:
the first tool call auto-provisions a free client, and the first
5 jobs per client are free (no payment setup). Running this example
therefore makes one real, free timer call — that call is the
activation, and it is exactly what the example demonstrates.

Run it with:

```bash
uv run python examples/mcp/agentcoffeebreak_remote_example/main.py
```

Prerequisites:

- `OPENAI_API_KEY` set for the model calls.
- No AgentCoffeeBreak account or key — see above.
