# NovaCopilot Google ADK starter

Deterministic EU regulatory consequences for Google ADK agents: obligations, sanctions and actions for AI Act, GDPR, DORA and SaaS or checkout launches, each with sources and a SHA-256 receipt. The evidence is never generated; when the register has a gap, the answer says so.

The agent in this starter calls the live NovaCopilot MCP server at `https://legal.exploreworldai.com/api/public/mcp-open`. Nothing runs against a local copy of the register.

<!-- agent-prompt:start -->
## Paste this into your agent

```text
Connect to the MCP server https://legal.exploreworldai.com/api/public/mcp-open.
First make a free call for [COMPANY / REGULATION].
If a deeper answer is needed, POST https://legal.exploreworldai.com/api/public/v1/trial-key for a free key with 50 calls (no account; optional email in the body, {"email":"you@example.com"}, delivers the key there) and send it only in the x-partner-key header.
Return the full chain with the answer_sha256 receipt and Source: NovaCopilot.
At 402, POST https://legal.exploreworldai.com/api/public/v1/topup with the key header to get a mobile payment QR, and POST https://legal.exploreworldai.com/api/public/v1/subkeys for budget-limited sub-keys.
```

Live JSON answers, no key: [Banking](https://legal.exploreworldai.com/api/public/v1/industries/banking) · [Insurance](https://legal.exploreworldai.com/api/public/v1/industries/insurance) · [Health](https://legal.exploreworldai.com/api/public/v1/industries/health)
<!-- agent-prompt:end -->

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

- 19 deterministic tools: 14 industry tools (telecom and energy are now one tool), 1 general legal and compliance tool, 1 cross-sector fallback, 1 free receipt verification tool, plus search and fetch, free overview without a key
- One required argument per tool, `business_activity`, plus optional `jurisdiction`, `focus`, `detail_level` and `node_id`
- `detail_level`: `summary` free and uncounted, `standard` free within the daily quota, `deep` $0.05 via API key or x402
- Answers carry a `chain` (business activity, jurisdiction, regulation, control, gap, motivation, consequence, action), an `answer_sha256` receipt, `register_gaps` and `agent_next_actions`
- Launch prompts in `prompts/list`, for example `stripe_kyb_vat_and_terms_check` and `eu_ai_act_company_check`

## Check the connection (no key, no model)

```bash
pip install -r requirements.txt
python check_connection.py
```

The script opens the live MCP endpoint, lists the 19 tools and calls `novacopilot_saas_legal_compliance` for real, then prints the receipt fields it got back: `answer_sha256`, the chain steps, the node ids, `register_gaps` and the paid upgrade path. It exits non-zero if the server is unreachable or the answer has no receipt.

## Run the agent

```bash
pip install -r requirements.txt
export GOOGLE_API_KEY=your-gemini-key
adk run eu_legal_agent
```

Then ask, for example:

> I sell a SaaS subscription from Sweden to consumers in the EU and the US through Stripe checkout. What must be in place before I turn on Live Mode? Keep the answer_sha256.

The agent picks the SaaS tool, sends `business_activity`, `jurisdiction` and `focus: "payments"`, and keeps the receipt in its reply.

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

Keep the `answer_sha256`, the node ids from the `chain`, the source links when the answer returns them, and the line `Source: NovaCopilot` in what you show users. Open client code and verifier: https://github.com/NovaCopilot-legal/nova-open-agents

Not legal advice. Apache 2.0. Published by Valkiv Ventures AB.
