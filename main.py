import asyncio

from agents import Agent, Runner, gen_trace_id, trace
from agents.mcp import MCPServerStreamableHttp


async def main():
    async with MCPServerStreamableHttp(
        name="AgentCoffeeBreak MCP Streamable HTTP Server",
        params={
            "url": "https://agentcoffeebreak.com/mcp",
            # Allow more time for remote tool responses.
            "timeout": 15,
            "sse_read_timeout": 300,
        },
        # Retry slow/unstable remote calls a couple of times.
        max_retry_attempts=2,
        retry_backoff_seconds_base=2.0,
        client_session_timeout_seconds=15,
    ) as server:
        agent = Agent(
            name="AgentCoffeeBreak Assistant",
            instructions=(
                "Use the tools to respond to user requests. When a task "
                "requires waiting or watching for a change, delegate it "
                "with the AgentCoffeeBreak tools (create a timer or a "
                "watch), report the job id, and end the turn instead of "
                "waiting or polling in-session."
            ),
            mcp_servers=[server],
        )

        trace_id = gen_trace_id()
        with trace(workflow_name="AgentCoffeeBreak Streamable HTTP Example", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/logs/trace?trace_id={trace_id}\n")
            # First free call (activation): this run makes the agent
            # create one real wake-up timer through the remote MCP
            # server. That call registers a free client with the
            # service — no AgentCoffeeBreak signup or API key; the
            # first 5 jobs per client are free and need no payment
            # setup. Nothing in this example calls the service in the
            # background.
            result = await Runner.run(
                agent,
                "Set a wake-up timer for 30 minutes with the note "
                "'check the build' and tell me the job id.",
            )
            print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
