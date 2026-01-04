# AI Chat Demo

Simple AI chat demo scripts using the Vercel AI SDK.

## Setup

Already completed:
- ✅ Dependencies installed
- ✅ `.env` file configured with API key

## Usage

### Option 1: Simple Chat (Recommended)

Uses direct fetch API for simplicity:

```bash
npm run simple
```

### Option 2: Advanced Chat

Uses Vercel AI SDK with conversation history:

```bash
npm run chat
```

**Note**: You may need to update the `baseURL` in `chat.ts` if using Cloudflare AI Gateway.

## Features

### simple-chat.ts
- ✅ Direct API calls
- ✅ Easy to understand
- ✅ No complex configuration
- ✅ Single message context

### chat.ts
- ✅ Full conversation history
- ✅ Vercel AI SDK integration
- ✅ Better context management
- ✅ More robust error handling

## Commands

Type your message and press Enter to chat with the AI.

Type `exit` to quit the application.

## Example

```
🤖 Simple AI Chat Demo
Type "exit" to quit

You: Hello!

AI: Thinking...

AI: Hello! How can I help you today?

You: What's the weather like?

AI: Thinking...

AI: I don't have access to real-time weather data...

You: exit

Goodbye! 👋
```

## Troubleshooting

If you get API errors:
1. Check that your `.env` file exists with the correct API key
2. Verify the API key is valid
3. For `chat.ts`, update the baseURL if using a gateway
4. Check your internet connection

## Files

- `simple-chat.ts` - Simple implementation using fetch
- `chat.ts` - Advanced implementation with AI SDK
- `.env` - API key configuration (not committed to git)
- `package.json` - Dependencies and scripts
