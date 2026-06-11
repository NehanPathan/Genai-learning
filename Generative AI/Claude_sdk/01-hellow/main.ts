import { query } from "@anthropic-ai/claude-agent-sdk";

const response = await query({
  prompt: "Hellow, how are you? My name is Nehan.",
});

async function main() {
  for await (const message of response) {
    // console.log(`Response: `, message);
    if (message.type === "result" && message.subtype === "success") {
      console.log(`>`, message.result);
    }
  }
}

main();

// Code Below show Cheap and direct way to use the Anthropic SDK without the agent wrapper,
// but it doesn't support streaming responses yet. 
// You can use it if you want to get the full response at once instead of streaming it.

// import Anthropic from "@anthropic-ai/sdk";

// const client = new Anthropic({
//   apiKey: process.env.ANTHROPIC_API_KEY,
// });

// const response = await client.messages.create({
//   model: "claude-3-5-haiku-latest",
//   max_tokens: 50,
//   messages: [
//     {
//       role: "user",
//       content: "Hello, my name is Nehan."
//     }
//   ]
// });

// console.log(response.content);
