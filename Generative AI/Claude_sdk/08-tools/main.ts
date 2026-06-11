import { query, tool, createSdkMcpServer } from "@anthropic-ai/claude-agent-sdk";
import { z } from "zod";

const getTemp = tool(
  "getTemp",
  "Get the temperature in a given city",
  {
    city: z.string().describe("The city to get the temperature of"),
  },
  async ({ city }, _extra) => {
    const url = `https://wttr.in/${encodeURIComponent(city)}?format=%C+%t`;

    const response = await fetch(url);
    const weather = await response.text();

    return {
      content: [
        {
          type: "text",
          text: `Current weather in ${city}: ${weather}`,
        },
      ],
    };
  }
);
const weatherServer = createSdkMcpServer({
    name: "weather",
    version: "1.0.0",
    tools: [getTemp],
});

async function main() {
    const schema = {
        type: "object",
        properties: {
            tempInCelsius: {
                type: "number",
                description: "The temperature in the city in Celsius",
            },
            tempInFahrenheit: {
                type: "number",
                description: "The temperature in the city in Fahrenheit",
            },
            conditions: {
                type: "string",
                description: "The conditions in the city",
            },
            suggestions: {
                type: "array",
                items: {
                    type: "string",
                    description: "Suggestions for the user",
                },
            },
        },
    }
  const stream = await query({
    prompt: "What is the temperature in Ahmedabad?",
    options: {
        outputFormat: {
            type: "json_schema",
            schema: schema,
        },
        mcpServers: {
            weather: weatherServer,
        },
        allowedTools: ["mcp__weather__getTemp"],
    },
  });

  for await (const message of stream) {
    if (
      message.type === "result" &&
      message.subtype === "success"
    ) {
      console.log(message.structured_output);
    }
  }
}

await main();
