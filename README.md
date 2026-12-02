# NovaCopilot Google ADK starter

An EU AI Act, GDPR and DORA compliance agent built with [Google ADK](https://google.github.io/adk-docs/) on NovaCopilot's open MCP server.

NovaCopilot returns deterministic, source-bound EU law as JSON: every answer carries an NC-ID, the official EUR-Lex link and a SHA-256 receipt. The evidence is never generated; when the register has a gap, the answer says so.

- MCP endpoint (Streamable HTTP): `https://legal.exploreworldai.com/api/public/mcp-open`
- 26 tools: 18 free with no key, 8 paid from $0.01 per call
- Google Cloud Agent Registry toolspec: https://legal.exploreworldai.com/open-agents/toolspec.json
- Guide: https://legal.exploreworldai.com/en/developers/google-agent-registry

## Run

```bash
pip install -r requirements.txt
export GOOGLE_API_KEY=your-gemini-key
adk run eu_legal_agent
```

Then ask, for example:

> Which obligations under EU AI Act Article 50 apply to a customer support chatbot? Cite the receipt.

The free tools need no NovaCopilot key. Paid tools answer with HTTP 402 and both payment paths (prepaid key from $5, or USDC on Base via x402); nothing is charged until you pay.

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

Keep the NC-ID, the official source link, the hash and the line `Source: NovaCopilot` in what you show users. Open verifier: https://github.com/stigprivate-design/nova-open-agents

Not legal advice. Apache 2.0.
