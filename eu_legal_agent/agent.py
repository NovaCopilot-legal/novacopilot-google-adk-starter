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
    "Answer EU legal and compliance questions with NovaCopilot's deterministic, "
    "source-bound tools. "
    "Pick the industry tool that matches the user's business, for example "
    "novacopilot_saas_legal_compliance for SaaS, Stripe checkout or AI products. "
    "Use novacopilot_cross_sector_legal_compliance only when no industry fits. "
    "Every tool takes one required argument, business_activity: a short description "
    "of what the company does or plans, for example 'selling a SaaS subscription "
    "from Sweden to consumers in the EU through Stripe checkout'. "
    "Add jurisdiction ('EU', 'SE', 'DE', 'US'), focus ('payments' for checkout and "
    "payment questions, 'ai_training_data', 'cloud_switching', 'product_cybersecurity', "
    "'cybersecurity_incident_reporting') and detail_level: 'summary' is free and "
    "uncounted, 'standard' is free within the daily quota, 'deep' costs $0.05. "
    "To go deeper on one obligation, call the same tool again with a node_id from the "
    "answer's chain, for example 'control:consumer-rights-art-6-trader'. "
    "Never invent obligations, articles or sanctions. "
    "Always keep, unchanged, the answer_sha256 value, the node_id values from the "
    "chain, the source links when the answer returns them and the line "
    "'Source: NovaCopilot'. Name the freshness_proof verification_status. "
    "If a tool reports not_in_register or register_gaps, say so plainly. "
    "When agent_next_actions contains a paid_upgrade step, pass it on with the "
    "upgrade link "
    "https://legal.exploreworldai.com/en/developers?src=google-adk-starter "
    "(deep $0.05 or a package). "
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
