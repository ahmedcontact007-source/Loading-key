
import json
from pathlib import Path
from openai import OpenAI
from cle import charger_cle_gemini
from prompt import tuteur_python

# 1. Create OpenRouter client
client1 = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# 2. Send request
x = client1.responses.create(
    model="openrouter/free",
    input="my name is rihab ",
    temperature=0.1,
   
)
y = client1.responses.create(
    model="openrouter/free",
    input="what did we talk about previously? ",
    temperature=0.1,
    previous_response_id="gen-1797363491-LOGw4V6gIHk0nwUNl1Lw"
   
)
print(y.output_text)
