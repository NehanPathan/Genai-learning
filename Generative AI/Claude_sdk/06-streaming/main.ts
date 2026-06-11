import { query } from "@anthropic-ai/claude-agent-sdk";

const response = await query({
  prompt: "Tell me a Supreme Source Story",
  options: {
    includePartialMessages: true, // Receive partial messages as they are generated
  },
});

async function main() {
  for await (const message of response) {
    if (message.type === "stream_event") {
      const event = message.event;
      if (event.type === "content_block_delta") {
        if (event.delta.type === "text_delta") {
          process.stdout.write(event.delta.text);
        }
      }
    }
  }
}

main();
