from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)


def analyze_insurance(text: str) -> str:
    prompt = f"""
You are an insurance expert.

Analyze this insurance document and return:

- Policy Holder Name
- Policy Number
- Vehicle Number
- Start Date
- End Date
- Insurance Type
- Key Notes

Document:
{text}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return response.choices[0].message.content
