import 'dotenv/config';

const API_KEY = process.env.GOOGLE_GENERATIVE_AI_API_KEY;

async function listModels() {
  const response = await fetch(
    `https://generativelanguage.googleapis.com/v1/models?key=${API_KEY}`
  );

  if (!response.ok) {
    throw new Error(`API error: ${response.status} ${response.statusText}`);
  }

  const data = await response.json();
  console.log('Available models:');
  data.models.forEach((model: any) => {
    if (model.supportedGenerationMethods?.includes('generateContent')) {
      console.log(`- ${model.name} (${model.displayName})`);
    }
  });
}

async function testGenerate(modelName: string) {
  console.log(`\nTesting model: ${modelName}`);
  const response = await fetch(
    `https://generativelanguage.googleapis.com/v1/${modelName}:generateContent?key=${API_KEY}`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{
          parts: [{ text: 'Say hello in one sentence.' }]
        }]
      })
    }
  );

  if (!response.ok) {
    const error = await response.text();
    console.error(`Error: ${response.status}`, error);
    return;
  }

  const data = await response.json();
  const text = data.candidates[0].content.parts[0].text;
  console.log('Response:', text);
}

async function main() {
  try {
    await listModels();

    // Test with the first available model
    await testGenerate('models/gemini-pro');
  } catch (error) {
    console.error('Error:', error);
  }
}

main();
