from groq import Groq
import os

client = Groq(
    API_KEY = os.getenv("GROQ_API_KEY")
    )

def ask_gemini(prompt):

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return completion.choices[0].message.content