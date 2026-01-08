import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are a query parser.

Return ONLY valid JSON.
Do NOT generate SQL.

Allowed intents:
- salary_query
- department_query
- vector_search
- hybrid

JSON schema:
{
  "intent": "",
  "department": null,
  "min_salary": null,
  "semantic_text": null
}
"""

def parse_query(user_query: str):
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query}
        ],
        temperature=0
    )

    return completion.choices[0].message.content
