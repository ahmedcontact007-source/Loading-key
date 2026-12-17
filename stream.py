
import json
from pathlib import Path
from openai import OpenAI
from cle import charger_cle_gemini
from prompt import tuteur_python

client1 = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# x = client1.chat.completions.create(
#     model="openrouter/free",
#     messages=[{"role":"user","content":"expliquez openai sdk"}],
#     temperature=0.1,
#     stream=True
# )
# for chunk in x:
#     text = chunk.choices[0].delta.content
#     if text:
#         print(text, end="", flush=True)

x = client1.responses.create(
    model="openrouter/free",
    input="Explain Python loops.",
    stream=True
)

for chunk in x:
    if chunk.type == "response.output_text.delta":
        print(chunk.delta, end="", flush=True)