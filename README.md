# API Stable

**Lower-cost AI APIs, with official API fallback.**

[API Stable](https://apistable.ai/) is a unified API for AI image, video and music models. One API key and one task interface give you access to many models, pay-as-you-go pricing in credits, lower-cost routes, and optional fallback to the official provider API for supported models.

- Website: https://apistable.ai/
- Documentation: https://docs.apistable.ai
- Pricing: https://apistable.ai/pricing

## Why API Stable

- **One interface for many models**: image, video and music generation (including Suno music) behind the same task API.
- **Pay as you go**: every model spec is priced in credits and USD, with no subscription required.
- **Lower-cost routes**: compare our price against official reference prices on the pricing page.
- **Official API fallback**: for supported models, requests can fall back to the official API when you need it.
- **Playground**: try each model online before you write code.

## Quick start

Tasks are asynchronous: create a task, then poll for its result.

```bash
# 1. Create a task
curl -X POST https://apistable.ai/api/v1/tasks/create_task \
  -H "Authorization: Bearer $APISTABLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "<model-id>", "input": { "prompt": "..." } }'

# 2. Poll for the result
curl https://apistable.ai/api/v1/tasks/<task_id> \
  -H "Authorization: Bearer $APISTABLE_API_KEY"
```

See the [documentation](https://docs.apistable.ai) for each model's exact parameters.

## Use it from AI apps and coding agents (MCP)

API Stable exposes an MCP server at `https://apistable.ai/mcp` with three tools:

| Tool | What it does |
| --- | --- |
| `list_apis` | List the available models and APIs |
| `get_api` | Get one API's parameters and pricing |
| `call_api` | Call an API and get the task result |

Add it to any MCP-capable client (Claude, Cursor, Codex and others) and let your agent discover and integrate the API for you.

## Links

- Website: https://apistable.ai/
- Docs: https://docs.apistable.ai
- Pricing: https://apistable.ai/pricing

---

API Stable is operated by BLUEORBIT TECHNOLOGIES LIMITED.
