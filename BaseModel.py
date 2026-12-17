from pydantic import BaseModel
from openai import OpenAI
from cle import charger_cle_gemini

class Student(BaseModel):
    name: str
    age: int
    course: str
    grade: float | None
# 1. Create OpenRouter client
client = OpenAI(
    api_key=charger_cle_gemini("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
response = client.responses.parse(
    model="openrouter/free",
    instructions="extract data if grade is unavailable use null",
    input="Ahmed is 22 and studies AI.",
    text={"format": {"type": "json_object"}}
)

# if student is not None:
#     print(student.name, student.age, student.grade)
print(response.output_text)