import 'dotenv/config';
import * as readline from 'readline';

// Simple chat demo using fetch API
const API_KEY = process.env.AI_GATEWAY_API_KEY;

// Create readline interface
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

function getUserInput(prompt: string): Promise<string> {
  return new Promise((resolve) => {
    rl.question(prompt, (answer) => {
      resolve(answer);
    });
  });
}

async function sendMessage(message: string): Promise<string> {
  try {
    // Using a generic OpenAI-compatible endpoint
    const response = await fetch('https://api.openai.com/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${API_KEY}`,
      },
      body: JSON.stringify({
        model: 'gpt-3.5-turbo',
        messages: [
          { role: 'system', content: 'You are a helpful assistant.' },
          { role: 'user', content: message }
        ],
        temperature: 0.7,
        max_tokens: 500,
      }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status} ${response.statusText}`);
    }

    const data = await response.json();
    return data.choices[0].message.content;
  } catch (error) {
    throw new Error(`Failed to get response: ${error instanceof Error ? error.message : 'Unknown error'}`);
  }
}

async function main() {
  console.log('🤖 Simple AI Chat Demo');
  console.log('Type "exit" to quit\n');

  while (true) {
    const userMessage = await getUserInput('You: ');

    if (userMessage.toLowerCase() === 'exit') {
      console.log('\nGoodbye! 👋');
      rl.close();
      break;
    }

    if (!userMessage.trim()) {
      continue;
    }

    try {
      console.log('\nAI: Thinking...');
      const aiResponse = await sendMessage(userMessage);
      console.log(`\nAI: ${aiResponse}\n`);
    } catch (error) {
      console.error('\n❌ Error:', error instanceof Error ? error.message : 'Unknown error');
      console.log('Please check your API key and try again.\n');
    }
  }
}

main().catch((error) => {
  console.error('Fatal error:', error);
  process.exit(1);
});
