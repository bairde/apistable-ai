#!/usr/bin/env bash
set -euo pipefail

: "${APISTABLE_API_KEY:?Set APISTABLE_API_KEY first (create one at https://apistable.ai/console/keys)}"

MODEL_ID="${1:-nano-banana-2}"
PROMPT="${2:-Minimalist studio photo of a ceramic coffee mug on warm oak wood, soft morning light}"

# 1. Create an asynchronous task
CREATE_RESPONSE=$(curl -sS -X POST "https://apistable.ai/api/v1/tasks/create_task" \
  -H "Authorization: Bearer ${APISTABLE_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"${MODEL_ID}\",\"input\":{\"prompt\":\"${PROMPT}\"}}")

echo "Create response: ${CREATE_RESPONSE}"

# 2. Poll the task by ID
# curl -sS "https://apistable.ai/api/v1/tasks/<task_id>" \
#   -H "Authorization: Bearer ${APISTABLE_API_KEY}"
