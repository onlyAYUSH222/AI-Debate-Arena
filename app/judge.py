import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

pro_argument = """
AI can replace human programmers because it can write code faster,
work continuously, reduce development costs, and automate many
programming tasks.
"""

con_argument = """
AI should not completely replace human programmers because software
requires human creativity, judgment, responsibility, security awareness,
and understanding of real-world requirements.
"""

prompt = f"""
You are a neutral AI debate judge.

Debate topic:
Should artificial intelligence replace human programmers?

PRO argument:
{pro_argument}

CON argument:
{con_argument}

Evaluate both sides.

Give each side a score out of 10 for:
1. Logic
2. Argument strength
3. Relevance
4. Clarity

Then:
- Calculate the total score for each side.
- Declare the winner.
- Give a short explanation for your decision.

Do not favor either side.
"""

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

print(response.text)