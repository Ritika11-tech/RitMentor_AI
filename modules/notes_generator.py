import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_notes(topic, level):

    prompt = f"""
    Generate well-organized study notes on: {topic}

    Student Level: {level}

    Include:
    1. Introduction
    2. Important concepts
    3. Detailed explanations
    4. Examples
    5. Key points
    6. Conclusion

    Use simple and understandable language.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    return response.choices[0].message.content