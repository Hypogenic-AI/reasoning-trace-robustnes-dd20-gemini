import os
import json
import requests
from tenacity import retry, wait_exponential, stop_after_attempt

class OpenRouterModel:
    def __init__(self, model_name="openai/gpt-4o", api_key=None):
        self.model_name = model_name
        self.api_key = api_key or os.getenv("OPENROUTER_KEY")
        self.url = "https://openrouter.ai/api/v1/chat/completions"

    @retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(5))
    def generate(self, prompt, system_prompt="You are a helpful assistant.", temperature=0.7, max_tokens=2048):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": self.model_name,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        response = requests.post(self.url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        result = response.json()
        return result['choices'][0]['message']['content'], result.get('usage', {})

if __name__ == "__main__":
    # Test
    model = OpenRouterModel()
    response, usage = model.generate("What is 2+2?")
    print(f"Response: {response}")
    print(f"Usage: {usage}")
