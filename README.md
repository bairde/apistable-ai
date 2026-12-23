# API Stable

**Lower-cost AI APIs, with official API fallback.**

[API Stable](https://apistable.ai/) is a unified API for AI image, video, 3D, and music models. One API key and one task interface give you access to 50+ production models, pay-as-you-go pricing in credits, lower-cost routes, and optional fallback to the official provider API for supported models.

This repository provides the official **Claude Code Plugin**, **Agent Skill**, **Remote MCP Server manifest**, and **HTTP quickstart examples** for API Stable.

- Website: https://apistable.ai/
- Documentation: https://docs.apistable.ai
- Pricing: https://apistable.ai/pricing
- API Keys & Console: https://apistable.ai/console/keys
- OpenAPI Spec: https://apistable.ai/openapi.json
- Live API Reference Index: https://apistable.ai/api-reference/index.json

## Why API Stable

- **One interface for many models**: image, video, 3D, and music generation (including Suno API) behind the same task API.
- **Pay as you go**: every model spec is priced in credits and USD, with no subscription required.
- **Lower-cost routes**: compare our price against official reference prices on the pricing page.
- **Official API fallback**: for supported models, requests can fall back to the official API when you need it.
- **Playground**: try each model online before you write code.

## Supported Model Families

| Category | Models |
| --- | --- |
| **Video** | Seedance 2.0 / 2.5 / 2.6 (incl. Fast, Mini & Official routes), Kling 4.5 Preview, MiniMax H3, Wan / HappyWan, Muse Video 2 |
| **Image** | Nano Banana / Nano Banana 2 / 2.1 / Pro, GPT Image 2 / 2.5 / 2.6 (incl. Official routes), Seedream 4.0 / 4.5 / 5.0 / 5.5, Qwen Image 2.0 / 3.0 |
| **Music** | [Suno API](https://apistable.ai/models/suno) (generate, extend, cover, lyrics timestamps, persona, WAV export) |
| **3D** | Seed3D 3.0 |

Query `GET https://apistable.ai/api/v1/models` or see [Pricing](https://apistable.ai/pricing) for the live list and current rates.

## Install as a Claude Code Plugin

This repository includes `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json` bundling both the integration Skill and the remote MCP server:

```text
/plugin marketplace add bairde/apistable-ai
/plugin install apistable@apistable
```

## Install the Agent Skill

Let your coding assistant (Claude Code, Codex, Cursor, Windsurf, etc.) integrate any API Stable endpoint into your codebase using the live schema at `https://apistable.ai/api-reference/index.json`:

```bash
# From the website
npx skills add https://apistable.ai --skill apistable-integration

# Or from this repository
npx skills add bairde/apistable-ai --skill apistable-integration
```

Skill source: [`skills/apistable-integration/SKILL.md`](skills/apistable-integration/SKILL.md).

## Connect via Remote MCP Server

API Stable exposes a stateless Streamable HTTP MCP server at `https://apistable.ai/mcp` (see [`server.json`](server.json) and [`.mcp.json`](.mcp.json)) with three tools:

| Tool | What it does |
| --- | --- |
| `list_apis` | List the available models and APIs with contract `revision` |
| `get_api` | Get one API's parameters, response schema, and pricing |
| `call_api` | Call a public API with your API key and get the result |

### Codex CLI

```bash
codex mcp add apistable --url https://apistable.ai/mcp --bearer-token-env-var APISTABLE_API_KEY
```

### Claude Code / Cursor / Generic MCP Clients

```json
{
  "mcpServers": {
    "apistable": {
      "type": "http",
      "url": "https://apistable.ai/mcp",
      "headers": {
        "Authorization": "Bearer ${APISTABLE_API_KEY}"
      }
    }
  }
}
```

## Quick start (HTTP API)

Tasks are asynchronous: create a task, then poll for its result.

```bash
# 1. Create a task
curl -X POST https://apistable.ai/api/v1/tasks/create_task \
  -H "Authorization: Bearer $APISTABLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "nano-banana-2", "input": { "prompt": "Studio product photo on oak wood" } }'

# 2. Poll for the result
curl https://apistable.ai/api/v1/tasks/<task_id> \
  -H "Authorization: Bearer $APISTABLE_API_KEY"
```

Runnable examples are available in [`examples/`](examples/):
- [`examples/curl-quickstart.sh`](examples/curl-quickstart.sh)
- [`examples/node-quickstart.mjs`](examples/node-quickstart.mjs)
- [`examples/python-quickstart.py`](examples/python-quickstart.py)

See the [documentation](https://docs.apistable.ai) for each model's exact parameters and webhook verification guide.

## Links

- Website: https://apistable.ai/
- Docs: https://docs.apistable.ai
- Pricing: https://apistable.ai/pricing
- MCP Guide: https://docs.apistable.ai/mcp-guide
- Integration Skill: https://docs.apistable.ai/skill
- Privacy Policy: https://apistable.ai/privacy
- License: [MIT](LICENSE)

---

API Stable is operated by BLUEORBIT TECHNOLOGIES LIMITED.
