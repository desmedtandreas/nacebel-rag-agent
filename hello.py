"""First Claude API call: sanity check for the setup (uv, API key, SDK)."""

import anthropic
from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"

# Reads .env and puts ANTHROPIC_API_KEY into the environment.
load_dotenv()

# With no arguments, the client picks up ANTHROPIC_API_KEY from the environment.
client = anthropic.Anthropic()

response = client.messages.create(
    max_tokens=1024,
    messages=[
        {
            "content": "Hello, world",
            "role": "user",
        }
    ],
    model=MODEL,
)

for block in response.content:
    if block.type == 'text':
        print(block.text)

print(response.usage)