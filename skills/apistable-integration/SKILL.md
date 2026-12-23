---
name: apistable-integration
description: Integrate any APIstable public API into a website or application. Use when implementing or maintaining APIstable model generation, media processing, uploads, task queries, voice operations, or balance access in the user's project.
---

# Integrate APIstable

Use the user's existing framework and conventions. This skill helps build an integration in their codebase; it does not require an MCP connection.

## Discover only the relevant contract

- Fetch https://apistable.ai/api-reference/index.json for the compact API and model directory. Do not load every detailed definition at once.
- Fetch https://apistable.ai/api-reference/OPERATION_ID.json for a selected API. For createTask, append `?model_id=MODEL_ID` to obtain the precise input/result schema for that model. Record the returned revision. Refresh the contract when it changes or the API rejects an outdated parameter.
- Check runtime model availability with GET /api/v1/models and GET /api/v1/models/{model_id}. A listed preview definition is not a promise that generation is enabled. The detailed response's live_available and actual API response are authoritative.
- Read only the selected operation's documentation and linked rules. The complete OpenAPI document is https://apistable.ai/openapi.json; human guides are at https://docs.apistable.ai. If live references cannot be fetched, use the bundled references/api-index.json as a discovery snapshot and disclose that availability is unverified; do not invent missing schemas.

## Implement in the user's project

Keep APISTABLE_API_KEY in server-side environment configuration, never a public browser variable. Scaffold placeholders if a key is unavailable; installation and code generation do not need a real key. Login, key creation and payments take place on the APIstable website.

Match the exact path/query/body, content type, error envelope and output schema from the chosen definition. Shared tasks accept `{model,input,callback_url?}`. Inputs differ by model; store_result, output_count and official_fallback go inside input and are not universal. Input in task responses is a JSON string, while result is an object or null. HTTP 200 on a query does not mean generation succeeded: inspect data.status.

For asynchronous operations, save task_id against the authenticated user of the application, display processing/succeeded/failed states, and poll at a bounded interval or implement authenticated callbacks. Check ownership again in the application's own task endpoints. Stop polling on terminal status; a client wait timeout does not change server task state.

Creation has no client idempotency key. Never automatically retry a write after a timeout or uncertain response: it may already have been accepted and could charge twice. Query known task IDs or recent tasks and reconcile first. Preserve HTTP status, business error and Retry-After where present.

Music requests execute one item and may natively return two tracks. Do not submit two executions or bill twice merely because two tracks are returned. Read current pricing from the chosen model documentation instead of hardcoding an inferred price.

For Webhooks, follow https://docs.apistable.ai/webhook-secret: verify HMAC over timestamp + '.' + raw request bytes, enforce timestamp freshness and deduplicate event IDs. Signing secrets are obtained manually from Console settings; API keys cannot retrieve them. Song-success and common task callbacks have different documented shapes.

Use the documented file retention/size limits. If a selected API supports streaming, implement its actual stream contract. Do not claim disabled LLM or other preview operations are available.

Validate the selected flow and a relevant failure path in the user's permitted test environment. Real paid API calls require authorization for that usage; do not make them merely to install the skill or check a connection. Report configuration still required and anything not verified.
