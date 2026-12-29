import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

topic = input("Enter your debate topic: ")

pro_prompt = f"""
You are the PRO debater.

Debate topic:
{topic}

Give a strong opening argument supporting the topic.

Rules:
- Give 3 clear arguments.
- Use logical reasoning.
- Give relevant examples.
- Keep the response under 250 words.
"""

con_prompt = f"""
You are the CON debater.

Debate topic:
{topic}

Give a strong opening argument opposing the topic.

Rules:
- Give 3 clear arguments.
- Challenge the PRO position.
- Use logical reasoning.
- Give relevant examples.
- Keep the response under 250 words.
"""

pro_response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=pro_prompt
)

con_response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=con_prompt
)

print("\n==============================")
print("          DEBATE")
print("==============================")

print("\n🔵 PRO:\n")
print(pro_response.text)

print("\n🔴 CON:\n")
print(con_response.text)

pro_rebuttal_prompt = f"""
You are the PRO debater in a formal debate.

Debate topic:
{topic}

Your original argument:
{pro_response.text}

The CON side argued:
{con_response.text}

Now give a rebuttal to the CON argument.

Rules:
- Directly address the CON's strongest points.
- Defend your original position.
- Point out weaknesses in the CON argument.
- Use logical reasoning.
- Do not simply repeat your opening argument.
- Keep the rebuttal under 200 words.
"""

pro_rebuttal = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=pro_rebuttal_prompt
)

print("\n==============================")
print("       🔵 PRO REBUTTAL")
print("==============================")

print(pro_rebuttal.text)
con_rebuttal_prompt = f"""
You are the CON debater in a formal debate.

Debate topic:
{topic}

Your original argument:
{con_response.text}

The PRO side's rebuttal:
{pro_rebuttal.text}

Now give a strong rebuttal to the PRO side.

Rules:
- Directly respond to the PRO rebuttal.
- Defend the CON position.
- Identify weaknesses in the PRO reasoning.
- Use logical reasoning and relevant examples.
- Do not simply repeat your opening argument.
- Keep the rebuttal under 200 words.
"""

con_rebuttal = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=con_rebuttal_prompt
)

print("\n==============================")
print("       🔴 CON REBUTTAL")
print("==============================")

print(con_rebuttal.text)

judge_prompt = f"""
You are a neutral AI debate judge.

Debate topic:
{topic}

PRO opening argument:
{pro_response.text}

CON opening argument:
{con_response.text}

PRO rebuttal:
{pro_rebuttal.text}

CON rebuttal:
{con_rebuttal.text}

Evaluate the complete debate based on:

1. Logic
2. Argument strength
3. Relevance
4. Clarity
5. Rebuttal quality

Give each side a score out of 10 for every criterion.

Calculate the total score.

Then declare:
- WINNER
- PRO total score
- CON total score
- Short explanation of your decision

Remain completely neutral.
"""

judge_response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=judge_prompt
)

print("\n==============================")
print("           ⚖️ JUDGE")
print("==============================")

print(judge_response.text)