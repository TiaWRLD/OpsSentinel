"""Day 1 spike: one agent, one fake tool, traced with Sentry."""

import asyncio
import os
import sys

import sentry_sdk
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.usage import UsageLimits

load_dotenv()

# Must run before the Agent is created: the Sentry integration hooks into Agent.__init__.
sentry_sdk.init(
    dsn=os.environ["SENTRY_DSN"],
    traces_sample_rate=1.0,
    # Lab data only, so prompts and tool results are safe to record.
    data_collection={"gen_ai": {"inputs": True, "outputs": True}},
)

agent = Agent(
    os.getenv("MODEL", "ollama:qwen3.5:4b"),
    name="ops-sentinel",
    instructions=(
        "You are a read-only SRE investigator. Call tools before drawing conclusions. "
        "Report only what the tool results show."
    ),
)


@agent.tool_plain
def check_service_health(service: str) -> dict:
    """Check the health endpoint of a service.

    Args:
        service: Service name, for example "orders-api".
    """
    # Fake data, to be replaced by a real HTTP check once the lab exists.
    return {"service": service, "status": "degraded", "latency_ms": 2300}


async def main() -> None:
    prompt = " ".join(sys.argv[1:]) or "The orders-api is very slow. What is happening?"
    # The request limit stops a confused model from looping forever.
    result = await agent.run(prompt, usage_limits=UsageLimits(request_limit=5))
    print(result.output)
    print(result.usage)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        sentry_sdk.flush()
