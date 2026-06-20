from google import genai
import json

from src.config import API_KEY

client = genai.Client(api_key=API_KEY)


def detect_persona(msg):
    prompt = f"""
Classify this customer message.

Personas:
1. Technical Expert
2. Frustrated User
3. Business Executive

Return JSON:

{{
    "persona": "",
    "reason": ""
}}

Message:
{msg}
"""

    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = res.text.strip()

    try:
        return json.loads(text)
    except:
        return {
            "persona": "Frustrated User",
            "reason": "fallback"
        }


if __name__ == "__main__":
    user_msg = input("Message: ")

    result = detect_persona(user_msg)

    print(result)