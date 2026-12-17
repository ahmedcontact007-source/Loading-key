from openai import OpenAI, AuthenticationError, RateLimitError
from cle import charger_cle_gemini

client1 = OpenAI(api_key=charger_cle_gemini("NVIDIA_API_KEY"), 
                 base_url="https://integrate.api.nvidia.com/v1")
question = input("Saisir un message")
try:
    response = client1.chat.completions.create(
        model="moonshotai/kimi-k3.1-pro", 
        messages=[
                {"role": "user", "content": question}],
                temperature=0.1,
    max_tokens=100,
    reasoning_effort="none",
    )
    print(response.choices[0].message.content)
except AuthenticationError:
    print("cle erronee")
except RateLimitError:
    print("wait")
except Exception as e:
    print( f"Unexpected error: {str(e)}")

