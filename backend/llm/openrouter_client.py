import os
from openai import OpenAI


class OpenRouterClient:

    def __init__(
        self,
        model="openai/gpt-oss-120b"
    ):
        api_key = os.getenv(
            "OPENROUTER_API_KEY"
        )

        if not api_key:
            raise ValueError(
                "OPENROUTER_API_KEY environment "
                "variable is not set."
            )

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key
        )

        self.model = model

    def generate(self, prompt, max_tokens=None):

        if max_tokens is None:
            max_tokens = int(
                os.getenv("OPENROUTER_MAX_TOKENS", "1024")
            )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=max_tokens
        )

        return response.choices[0].message.content.strip()