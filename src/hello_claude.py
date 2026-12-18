# hello_claude.py
# this is the first test to prove sign in works

import anthropic
from dotenv import load_dotenv

load_dotenv()                  
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=2000,
    output_config={"effort": "low"},
    messages=[{"role": "user", "content": "In one sentence, what is data loss prevention?"}],
)
print(next(block.text for block in response.content if block.type == "text"))
