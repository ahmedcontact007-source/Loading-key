from openai import OpenAI
from cle import charger_cle_gemini

client1 = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1")

x = client1.responses.create(
    model="openrouter/free",
    tools = [{"type" : "web_search",
              "filters": {"allowed_domains": ["https://www.orange.ma/"]}}],
    instructions = "N'inventez pas les réponses si vous ne savez pas comment répondre",
    
    input="quels sont les forfaits disponibles actuelement au niveau d'orange maroc? pour 17 decembre 2026"
)


print(x.output_text)