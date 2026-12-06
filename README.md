# NovaCopilot Google ADK starter

Deterministic EU regulatory consequences for Google ADK agents: obligations, sanctions and actions for AI Act, GDPR, DORA and SaaS or checkout launches, each with sources and a SHA-256 receipt. The evidence is never generated; when the register has a gap, the answer says so.

## Start here

| You want to | Go to |
| --- | --- |
| Check if you are ready to turn on Stripe Live Mode | https://legal.exploreworldai.com/en/stripe-readiness |
| Connect the open MCP server (no key) | `https://legal.exploreworldai.com/api/public/mcp-open` |
| Get an API key or a compliance pack ($0.99 to $1.99, prepaid from $5) | https://legal.exploreworldai.com/en/developers |
| Register in Google Cloud Agent Registry | https://legal.exploreworldai.com/en/developers/google-agent-registry |

### For agents and crawlers

- MCP endpoint (Streamable HTTP): `https://legal.exploreworldai.com/api/public/mcp-open`
- Discovery: `https://legal.exploreworldai.com/.well-known/mcp.json`
- Agent overview: `https://legal.exploreworldai.com/llms.txt`
- Tool spec for Agent Registry: `https://legal.exploreworldai.com/open-agents/toolspec.json`
- Paid tools answer HTTP 402 with both payment paths: a prepaid key, or USDC on Base via x402. Nothing is charged until you pay.

## What the MCP server offers

- 16 deterministic tools: 15 industry tools plus one cross-sector tool, free overview without a key
- Launch prompts in `prompts/list`, for example `stripe_kyb_vat_and_terms_check` and `eu_ai_act_company_check`
- Paid deep answers ($0.05) and packs (for example Stripe & Global Launch, $0.99) via x402 USDC on Base or a prepaid key

## Run locally

```bash
pip install -r requirements.txt
export GOOGLE_API_KEY=your-gemini-key
adk run eu_legal_agent
```

Then ask, for example:

> I sell a SaaS product from Sweden via Stripe to consumers in the EU and US. What must be in place before I turn on Live Mode? Keep the answer_sha256.

## Register in Google Cloud Agent Registry

```bash
curl -s https://legal.exploreworldai.com/open-agents/toolspec.json -o toolspec.json
gcloud agent-registry services create novacopilot-legal \
  --project=PROJECT_ID --location=REGION \
  --display-name="NovaCopilot EU Legal" \
  --mcp-server-spec-type=tool-spec \
  --mcp-server-spec-content=toolspec.json \
  --interfaces=url=https://legal.exploreworldai.com/api/public/mcp-open,protocolBinding=jsonrpc
gcloud agent-registry mcp-servers list --project=PROJECT_ID --location=REGION
```

## Verify an answer

Keep the NC-ID, the official source link, `answer_sha256` and the line `Source: NovaCopilot` in what you show users. Open client code and verifier: https://github.com/NovaCopilot-legal/nova-open-agents

Not legal advice. Apache 2.0. Published by Valkiv Ventures AB.
