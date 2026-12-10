from openai import OpenAI
from cle import charger_cle_gemini
assistant = []
client1 = OpenAI(api_key=charger_cle_gemini("NVIDIA_API_KEY"), 
                 base_url="https://integrate.api.nvidia.com/v1")

response = client1.chat.completions.create(
    model="moonshotai/kimi-k3.1-pro",
    messages=[{"role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?"
        },
        {
          "type": "image_url",
          "image_url": {
            "url": "https://assets.ngc.nvidia.com/products/api-catalog/phi-3-5-vision/example1b.jpg"
          }
        }]}]
)

print(response.choices[0].message.content)