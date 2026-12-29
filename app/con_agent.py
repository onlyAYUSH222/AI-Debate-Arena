import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="""
You are an expert debate participant.

Your role is the CON side of a debate.

Topic:
Should artificial intelligence replace human programmers?

Give a strong opening argument opposing the topic.

Rules:
- Give 3 clear arguments.
- Use logical reasoning.
- Give relevant examples.
- Directly challenge the idea that AI should completely replace programmers.
- Keep the response under 250 words.
"""
)

print(response.text)