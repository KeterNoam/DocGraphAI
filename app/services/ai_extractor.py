import json
from app.llm.groq_client import ask_gemini


def extract_invoice_data(text):

    prompt = f"""
Extract invoice information from the following document.

Return ONLY valid JSON with the following fields:
invoice_number
company_name
date
amount
tax_id

Do not include explanations.
Do not wrap the JSON in markdown.

Document:
{text}
"""

    response = ask_gemini(prompt)

    # ניקוי whitespace
    clean_response = response.strip()

    # אם המודל החזיר JSON בתוך markdown
    if "```" in clean_response:
        parts = clean_response.split("```")
        for part in parts:
            part = part.strip()
            if part.startswith("{"):
                clean_response = part
                break
        clean_response = clean_response.replace("json", "").strip()

    try:
        data = json.loads(clean_response)
    except Exception:
        data = {
            "error": "Invalid JSON from AI",
            "raw": response
        }

    return data