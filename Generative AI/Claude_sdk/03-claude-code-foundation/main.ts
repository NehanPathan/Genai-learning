import { query } from "@anthropic-ai/claude-agent-sdk";

const response = await query({
  prompt: "Can u write a hello.ts file and add some code into it",
  options: {
    allowedTools: ["Read", "Edit", "Write", "Bash"],
    settingSources: ["user", "project"],
  },
});

async function main() {
  for await (const message of response) {
    if (message.type === "assistant") {
      console.log(`Assistant: `, message.message);
    } else if (message.type === "result" && message.subtype === "success") {
      console.log(`Result: `, message.result);
    }
  }
}

main();
