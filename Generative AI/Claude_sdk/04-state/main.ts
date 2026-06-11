/**
 * Claude Agent SDK - Session Management Examples
 *
 * Covers:
 * 1. Stateless Calls
 * 2. Continue Last Session
 * 3. Custom Session ID
 * 4. File Checkpointing
 */

import { query } from "@anthropic-ai/claude-agent-sdk";

async function printResponse(stream: AsyncIterable<any>) {
  let sessionId: string | undefined;

  for await (const message of stream) {
    // Session information is usually available
    // in system messages.
    if (message.type === "system" && message.session_id) {
      sessionId = message.session_id;
    }

    // Final response from Claude
    if (message.type === "result" && message.subtype === "success") {
      console.log("\n🤖 Claude:");
      console.log(message.result);
    }
  }

  return sessionId;
}

/* =====================================================
   1. STATELESS CALL (DEFAULT BEHAVIOUR)
   ===================================================== */

async function statelessExample() {
  console.log("\n========== STATELESS EXAMPLE ==========\n");

  await printResponse(
    query({
      prompt: "My name is Nehan.",
    }),
  );

  // New request
  // Claude starts from scratch
  await printResponse(
    query({
      prompt: "What is my name?",
    }),
  );

  /**
   * Expected:
   * Claude will NOT know your name because
   * every query is independent.
   */
}

/* =====================================================
   2. CONTINUE PREVIOUS SESSION
   ===================================================== */

async function continueSessionExample() {
  console.log("\n========== CONTINUE SESSION ==========\n");

  await printResponse(
    query({
      prompt: "My name is Nehan.",
    }),
  );

  await printResponse(
    query({
      prompt: "What is my name?",
      options: {
        continue: true,
      },
    }),
  );

  /**
   * Expected:
   * Claude remembers "Nehan"
   * because we're continuing
   * the latest session.
   */
}

/* =====================================================
   3. CUSTOM SESSION ID
   ===================================================== */

async function customSessionExample() {
  console.log("\n========== CUSTOM SESSION ==========\n");

  const sessionId = await printResponse(
    query({
      prompt: "My name is Nehan.",
    }),
  );

  console.log("\nStored Session ID:");
  console.log(sessionId);

  if (!sessionId) {
    console.log("No session id found.");
    return;
  }

  await printResponse(
    query({
      prompt: "What is my name?",
      options: {
        sessionId,
      },
    }),
  );

  /**
   * Production Pattern:
   *
   * Save sessionId in database
   *
   * users table
   * -----------------------
   * id | sessionId
   * -----------------------
   * 1  | abc123
   *
   * Later:
   * Retrieve sessionId
   * Resume conversation
   */
}

/* =====================================================
   4. FILE CHECKPOINTING
   ===================================================== */

async function checkpointExample() {
  console.log("\n========== FILE CHECKPOINTING ==========\n");

  await printResponse(
    query({
      prompt: "My phone number is 9876543210.",
      options: {
        enableFileCheckpointing: true,
      },
    }),
  );

  /**
   * Stop application
   * Restart application
   *
   * Conversation history
   * remains available
   * through checkpoint files.
   */

  await printResponse(
    query({
      prompt: "What is my phone number?",
      options: {
        continue: true,
        enableFileCheckpointing: true,
      },
    }),
  );
}

/* =====================================================
   REAL WORLD CHATBOT PATTERN
   ===================================================== */

async function productionPattern() {
  console.log("\n========== PRODUCTION PATTERN ==========\n");

  // Assume fetched from DB
  const userSessionId = "user-123-session";

  await printResponse(
    query({
      prompt: "Tell me about GenAI.",

      options: {
        // Maintain conversation for this user
        sessionId: userSessionId,

        // Persist locally
        enableFileCheckpointing: true,
      },
    }),
  );
}

/* =====================================================
   RUN EXAMPLES
   ===================================================== */

async function main() {
  await statelessExample();

  await continueSessionExample();

  await customSessionExample();

  await checkpointExample();

  await productionPattern();
}

main().catch(console.error);
