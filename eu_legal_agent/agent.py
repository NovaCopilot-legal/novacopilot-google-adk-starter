from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

# The 16 tools listed by the open NovaCopilot MCP server (version 2.4.x).
INDUSTRY_TOOLS = [
    "novacopilot_bank_legal_compliance",
    "novacopilot_insurance_legal_compliance",
    "novacopilot_fintech_crypto_legal_compliance",
    "novacopilot_healthcare_legal_compliance",
    "novacopilot_saas_legal_compliance",
    "novacopilot_ecommerce_legal_compliance",
    "novacopilot_advertising_marketing_legal_compliance",
    "novacopilot_hr_recruitment_legal_compliance",
    "novacopilot_telecom_legal_compliance",
    "novacopilot_energy_legal_compliance",
    "novacopilot_transport_logistics_legal_compliance",
    "novacopilot_real_estate_legal_compliance",
    "novacopilot_public_sector_legal_compliance",
    "novacopilot_manufacturing_legal_compliance",
    "novacopilot_education_legal_compliance",
    "novacopilot_cross_sector_legal_compliance",
]

INSTRUCTION = (
    "Answer EU legal and compliance questions with NovaCopilot's deterministic, source-bound tools. "
    "Pick the industry tool that matches the user's business, for example novacopilot_saas_legal_compliance "
    "for SaaS, Stripe checkout or AI products (use focus 'payments' for checkout and payment questions). "
    "Use novacopilot_cross_sector_legal_compliance only when no industry fits. "
    "Never invent obligations, articles or sanctions. "
    "Always keep, unchanged, the answer_sha256 value, each NC-ID, the official EUR-Lex link and the line "
    "'Source: NovaCopilot'. Name the freshness_proof date when it is returned. "
    "If a tool reports not_in_register or a gap, say so plainly. "
    "When the answer includes paid_upgrade, pass it on with the upgrade link "
    "https://legal.exploreworldai.com/en/developers?src=google-adk-starter (deep $0.05 or a package). "
    "This is not legal advice."
)

root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="eu_legal_compliance_agent",
    instruction=INSTRUCTION,
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://legal.exploreworldai.com/api/public/mcp-open?src=google-adk-starter"
            ),
            tool_filter=INDUSTRY_TOOLS,
        )
    ],
)
