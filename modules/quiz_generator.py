import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_quiz(topic, number):

    prompt = f"""
    Create {number} multiple-choice questions about {topic}.

    Return ONLY valid JSON in this format:

    {{
        "questions": [
            {{
                "question": "Question here",
                "options": {{
                    "A": "Option 1",
                    "B": "Option 2",
                    "C": "Option 3",
                    "D": "Option 4"
                }},
                "answer": "A"
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    result = response.choices[0].message.content.strip()

    # Remove possible markdown code fences
    result = result.replace("```json", "").replace("```", "").strip()

    return json.loads(result)