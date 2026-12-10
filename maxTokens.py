from openai import OpenAI
from cle import charger_cle_gemini
from prompt import tuteur_python

client1 = OpenAI(api_key=charger_cle_gemini("NVIDIA_API_KEY"), 
                 base_url="https://integrate.api.nvidia.com/v1")
question = input("Saisir un message")

response = client1.chat.completions.create(
    model="moonshotai/kimi-k3.1-pro", 
    messages=[{"role": "system", "content": tuteur_python()},
              {"role": "user", "content": question}],
              temperature=0.1,
max_tokens=100,
reasoning_effort="none",
)

print(response.choices[0].message.content)