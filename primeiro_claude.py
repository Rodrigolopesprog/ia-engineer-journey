import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

resposta = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=300,
    messages=[{"role": "user", "content": "Em 3 linhas, porque é que o ribeye é o corte mais vendido na Hangus.pt?"}]
)
print(resposta.content[0].text)
