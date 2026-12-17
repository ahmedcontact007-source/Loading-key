import json
from pathlib import Path
from openai import OpenAI
from cle import charger_cle_gemini
from prompt import tuteur_python

client1 = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

response = client1.responses.create(
    model="openrouter/free",
    instructions=tuteur_python(),
    input="salut expliquez moi la loi d'ohm"
)

output_path = Path(__file__).with_name("response.json")
with output_path.open("w", encoding="utf-8") as f:
    json.dump(response.model_dump(mode="json"), f, indent=2, ensure_ascii=False)

print(response.output[1].content[0].text)
print(response.output_text)
