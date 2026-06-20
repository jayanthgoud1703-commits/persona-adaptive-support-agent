from google import genai

from src.config import API_KEY

client = genai.Client(
    api_key=API_KEY
)


def generate_reply(query, persona, docs):
    context = ""

    for doc in docs:
        context += doc + "\n\n"

    if persona == "Technical Expert":
        style = """
Provide:
- technical details
- root cause
- troubleshooting steps
"""
    elif persona == "Frustrated User":
        style = """
Be empathetic.
Use simple language.
Provide action steps.
"""
    else:
        style = """
Be concise.
Focus on business impact.
Avoid technical details.
"""

    prompt = f"""
Customer Persona:
{persona}

Instructions:
{style}

Context:
{context}

Answer ONLY from the context.

Question:
{query}
"""

    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return res.text