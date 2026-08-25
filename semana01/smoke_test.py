"""Verifica se a chave da API esta configurada e o SDK responde."""

import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY nao encontrada. Copie .env.example para .env.")

    client = Anthropic()
    resposta = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=64,
        messages=[{"role": "user", "content": "Responda apenas: setup ok"}],
    )
    print(resposta.content[0].text)


if __name__ == "__main__":
    main()
