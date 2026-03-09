from groq import Groq

client = Groq(
    api_key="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"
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