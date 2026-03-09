from groq import Groq
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

# create client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_gemini(prompt):

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return completion.choices[0].message.content