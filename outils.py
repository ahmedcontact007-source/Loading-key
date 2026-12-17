import json
from openai import OpenAI
from cle import charger_cle_gemini
def python_cout(nombre_heures) :
    return 100*nombre_heures
# 1. Create OpenRouter client
client1 = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
response = client1.responses.create(
    model="openrouter/free",
    input="Combien coute 5H du Python chez GoMyCode?",
    tools= [{
    "type": "function",
    "name": "python_cout",
    "description": "Calculate course price in MAD.",
    "parameters": {
        "type": "object",
        "properties": {
            "nombre_heures": {"type": "integer", "description": "Number of hours"}
        },
        "required": ["nombre_heures"],
        "additionalProperties": False
    },
    "strict": True
}]
)

outputs = []
for item in response.output:
    if item.type != "function_call":
        continue
    if item.name != "python_cout":
        raise ValueError("Unexpected tool")
    args = json.loads(item.arguments)
    nombre_heures = args["nombre_heures"]
    if not isinstance(nombre_heures, int) or nombre_heures < 0:
        answer = "Invalid quantity"
    else:
        answer = str(python_cout(nombre_heures))
    outputs.append({
        "type": "function_call_output",
        "call_id": item.call_id,
        "output": answer
    })

if outputs:
    final = client1.responses.create(
        model="openrouter/free",
        previous_response_id=response.id,
        tools=[{
    "type": "function",
    "name": "python_cout",
    "description": "Calculate course price in MAD.",
    "parameters": {
        "type": "object",
        "properties": {
            "nombre_heures": {"type": "integer", "description": "Number of hours"}
        },
        "required": ["nombre_heures"],
        "additionalProperties": False
    },
    "strict": True
}],
        input=outputs
    )
    print(final.output_text)
else:
    print(response.output_text)