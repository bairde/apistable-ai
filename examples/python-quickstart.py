import json
import os
import time
import urllib.request

API_KEY = os.environ.get("APISTABLE_API_KEY")
if not API_KEY:
    raise SystemExit("Set APISTABLE_API_KEY (create one at https://apistable.ai/console/keys)")

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

payload = json.dumps(
    {
        "model": "nano-banana-2",
        "input": {
            "prompt": "Minimalist studio photo of a ceramic coffee mug on warm oak wood, soft morning light"
        },
    }
).encode("utf-8")

req = urllib.request.Request(
    "https://apistable.ai/api/v1/tasks/create_task",
    data=payload,
    headers=HEADERS,
    method="POST",
)
with urllib.request.urlopen(req, timeout=30) as resp:
    created = json.loads(resp.read().decode("utf-8"))

task_id = created.get("data", {}).get("task_id")
print("Created task:", task_id)

while task_id:
    time.sleep(3)
    poll_req = urllib.request.Request(
        f"https://apistable.ai/api/v1/tasks/{task_id}",
        headers=HEADERS,
        method="GET",
    )
    with urllib.request.urlopen(poll_req, timeout=30) as resp:
        polled = json.loads(resp.read().decode("utf-8"))
    status = polled.get("data", {}).get("status")
    print("Status:", status)
    if status in ("succeeded", "failed"):
        print(json.dumps(polled.get("data"), indent=2, ensure_ascii=False))
        break
