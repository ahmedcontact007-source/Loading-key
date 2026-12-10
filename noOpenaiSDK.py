import os

import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("NVIDIA_API_KEY")
if not api_key:
    raise RuntimeError("NVIDIA_API_KEY is not set in the environment or .env file.")

invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
stream = True

headers = {
    "Authorization": f"Bearer {api_key}",
    "Accept": "text/event-stream" if stream else "application/json",
}

payload = {
    "messages": [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What is in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://assets.ngc.nvidia.com/products/api-catalog/phi-3-5-vision/example1b.jpg"
                    },
                },
            ],
        }
    ],
    "model": "moonshotai/kimi-k3.1-pro",
    "max_tokens": 16384,
    "seed": 0,
    "stream": stream,
    "reasoning_effort": "low",
}

response = requests.post(
    invoke_url,
    headers=headers,
    json=payload,
    stream=stream,
    timeout=(10, 120),
)

if not response.ok:
    raise RuntimeError(
        f"NVIDIA API returned HTTP {response.status_code}: {response.text}"
    )

if stream:
    for line in response.iter_lines():
        if line:
            print(line.decode("utf-8"))
else:
    print(response.json())
