const apiKey = process.env.APISTABLE_API_KEY;
if (!apiKey) {
  throw new Error("Set APISTABLE_API_KEY (create one at https://apistable.ai/console/keys)");
}

const headers = {
  Authorization: `Bearer ${apiKey}`,
  "Content-Type": "application/json",
};

const createRes = await fetch("https://apistable.ai/api/v1/tasks/create_task", {
  method: "POST",
  headers,
  body: JSON.stringify({
    model: "nano-banana-2",
    input: {
      prompt: "Minimalist studio photo of a ceramic coffee mug on warm oak wood, soft morning light",
    },
  }),
});

if (!createRes.ok) {
  throw new Error(`Create task failed (${createRes.status}): ${await createRes.text()}`);
}

const created = await createRes.json();
const taskId = created?.data?.task_id;
console.log("Created task:", taskId);

while (taskId) {
  await new Promise((resolve) => setTimeout(resolve, 3000));
  const pollRes = await fetch(`https://apistable.ai/api/v1/tasks/${taskId}`, { headers });
  const polled = await pollRes.json();
  const status = polled?.data?.status;
  console.log("Status:", status);
  if (status === "succeeded" || status === "failed") {
    console.log(JSON.stringify(polled.data, null, 2));
    break;
  }
}
