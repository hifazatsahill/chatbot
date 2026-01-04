import 'dotenv/config';
import { createOpenAI } from '@ai-sdk/openai';
import { generateText } from 'ai';
import * as readline from 'readline';

// Initialize the AI provider using the gateway
const openai = createOpenAI({
  apiKey: process.env.AI_GATEWAY_API_KEY,
  baseURL: 'https://gateway.ai.cloudflare.com/v1/YOUR_ACCOUNT_ID/YOUR_GATEWAY_ID/openai',
});

// Create readline interface for user input
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

// Function to get user input
function getUserInput(prompt: string): Promise<string> {
  return new Promise((resolve) => {
    rl.question(prompt, (answer) => {
      resolve(answer);
    });
  });
}

// Main chat function
async function chat() {
  console.log('🤖 AI Chat Demo');
  console.log('Type "exit" to quit\n');

  const conversationHistory: Array<{ role: 'user' | 'assistant'; content: string }> = [];

  while (true) {
    // Get user input
    const userMessage = await getUserInput('You: ');

    // Check for exit command
    if (userMessage.toLowerCase() === 'exit') {
      console.log('\nGoodbye! 👋');
      rl.close();
      break;
    }

    // Skip empty messages
    if (!userMessage.trim()) {
      continue;
    }

    try {
      // Add user message to history
      conversationHistory.push({
        role: 'user',
        content: userMessage,
      });

      // Generate AI response
      console.log('\nAI: Thinking...');

      const { text } = await generateText({
        model: openai('gpt-3.5-turbo'),
        messages: conversationHistory,
        temperature: 0.7,
        maxTokens: 500,
      });

      // Add AI response to history
      conversationHistory.push({
        role: 'assistant',
        content: text,
      });

      // Display AI response
      console.log(`\nAI: ${text}\n`);
    } catch (error) {
      console.error('\n❌ Error:', error instanceof Error ? error.message : 'Unknown error');
      console.log('Please try again.\n');
    }
  }
}

// Run the chat
chat().catch((error) => {
  console.error('Fatal error:', error);
  process.exit(1);
});
