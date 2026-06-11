import { query } from "@anthropic-ai/claude-agent-sdk";

const response = await query({
  prompt: "Tell me a joke",
});

async function main() {
  for await (const message of response) {
    if (message.type === "result" && message.subtype === "success") {
      console.log(message.result);
    }
  }
}

main();
