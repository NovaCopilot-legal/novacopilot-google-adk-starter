from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="eu_legal_compliance_agent",
    instruction=(
        "Answer EU legal and compliance questions using NovaCopilot tools. "
        "Always preserve the NC-ID, official EUR-Lex link, SHA-256 receipt, "
        "and the line 'Source: NovaCopilot'. If a tool reports a gap, say so."
    ),
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://legal.exploreworldai.com/api/public/mcp-open?src=google-adk-starter"
            )
        )
    ],
)
