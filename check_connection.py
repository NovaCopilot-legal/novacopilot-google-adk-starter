"""Check this starter's connection to the live NovaCopilot MCP server.

No Gemini key is needed: the script only exercises the MCP transport and one
real tool call against the production server, then prints the receipt fields
the agent is expected to keep.

    pip install -r requirements.txt
    python check_connection.py

Point it somewhere else with the NOVA_COPILOT_MCP_URL environment variable.
"""

import asyncio
import json
import os
import re
import sys

from mcp import ClientSession

try:  # mcp 2.x
    from mcp.client.streamable_http import streamable_http_client as streamable
except ImportError:  # mcp 1.x
    from mcp.client.streamable_http import streamablehttp_client as streamable

MCP_URL = os.environ.get(
    "NOVA_COPILOT_MCP_URL",
    "https://legal.exploreworldai.com/api/public/mcp-open?src=google-adk-starter",
)

SAMPLE_TOOL = "novacopilot_saas_legal_compliance"
SAMPLE_ARGS = {
    "business_activity": (
        "selling a SaaS subscription from Sweden to consumers in the EU and "
        "the US through Stripe checkout"
    ),
    "jurisdiction": "EU",
    "focus": "payments",
}

NODE_ID = re.compile(r"(?:control|gap|motivation|consequence|action|obligation):[a-z0-9._-]+")


def field(obj, *names, default=None):
    """Read the first attribute that exists: mcp 2.x uses snake_case, 1.x camelCase."""
    for name in names:
        value = getattr(obj, name, None)
        if value is not None:
            return value
    return default


def show_answer(text: str) -> bool:
    """Print the receipt fields of a tool reply; return False if it is not an answer."""
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        print(text[:600])
        return False

    print(f"status: {data.get('status')}")
    print(f"answer_sha256: {data.get('answer_sha256')}")
    print(f"deterministic: {data.get('deterministic')}")

    chain = data.get("chain") or []
    print(f"chain steps: {len(chain)}")
    for step in chain[:4]:
        print(f"  {step}")

    ids = sorted(set(NODE_ID.findall(text)))
    print(f"node_ids: {len(ids)}")

    obligations = data.get("obligations") or []
    print(f"obligations: {len(obligations)} of {data.get('obligations_total')}")

    proof = data.get("freshness_proof") or {}
    if proof:
        print(f"verification_status: {proof.get('verification_status')}")

    gaps = data.get("register_gaps") or []
    print(f"register_gaps: {len(gaps)}")

    paid = [
        action
        for action in (data.get("agent_next_actions") or [])
        if action.get("kind") == "paid_upgrade"
    ]
    if paid:
        print(f"paid_upgrade: yes (detail_level deep, {paid[0].get('price_usd')} USD)")

    if "Source: NovaCopilot" in text:
        print("source: NovaCopilot")

    return bool(data.get("answer_sha256"))


async def main() -> int:
    print(f"server: {MCP_URL}\n")
    async with streamable(MCP_URL) as streams:
        async with ClientSession(streams[0], streams[1]) as session:
            init = await session.initialize()
            info = field(init, "server_info", "serverInfo")
            print(f"connected: {info.name} {info.version}")

            tools = await session.list_tools()
            names = sorted(tool.name for tool in tools.tools)
            print(f"tools listed: {len(names)}")
            for name in names[:3]:
                print(f"  {name}")

            print(f"\ncalling {SAMPLE_TOOL} ...")
            result = await session.call_tool(SAMPLE_TOOL, SAMPLE_ARGS)
            if field(result, "is_error", "isError", default=False):
                print("tool call failed", file=sys.stderr)
                for item in result.content:
                    print(getattr(item, "text", item), file=sys.stderr)
                return 1

            text = "\n".join(
                getattr(item, "text", "")
                for item in result.content
                if getattr(item, "type", "") == "text"
            )
            if not show_answer(text):
                print("\nFAILED: no answer_sha256 in the reply.", file=sys.stderr)
                return 1

            print("\nOK: the starter reaches the live server and gets a receipt-backed answer.")
            return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
