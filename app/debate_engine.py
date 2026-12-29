import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.6-flash"
_client = None
PROXY_ENV_VARS = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "ALL_PROXY",
    "http_proxy",
    "https_proxy",
    "all_proxy",
)


class DebateEngineError(RuntimeError):
    """Raised when the debate engine cannot complete a Gemini request."""


def get_client():
    global _client

    if _client is None:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise DebateEngineError(
                "GEMINI_API_KEY is missing. Configure it in Streamlit Secrets or your .env file."
            )

        if os.getenv("GEMINI_USE_SYSTEM_PROXY") != "1":
            for proxy_var in PROXY_ENV_VARS:
                os.environ.pop(proxy_var, None)

        retry_options = types.HttpRetryOptions(
            attempts=5,
            initial_delay=2.0,
            exp_base=2.0,
            max_delay=30.0,
            jitter=1.0,
            http_status_codes=[408, 429, 500, 502, 503, 504]
        )

        http_options = types.HttpOptions(
            retry_options=retry_options
        )

        _client = genai.Client(
            api_key=api_key,
            http_options=http_options
        )

    return _client


def generate_text(prompt):
    try:
        response = get_client().models.generate_content(
            model=MODEL,
            contents=prompt
        )
    except Exception as exc:
        raise DebateEngineError(f"Gemini request failed: {exc}") from exc

    text = getattr(response, "text", None)

    if not text:
        raise DebateEngineError("Gemini returned an empty response.")

    return text


def generate_pro_argument(topic):
    prompt = f"""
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

    return generate_text(prompt)

def generate_con_argument(topic):
    prompt = f"""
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

    return generate_text(prompt)

def generate_pro_rebuttal(topic, pro_argument, con_argument):
    prompt = f"""
You are the PRO debater in a formal debate.

Debate topic:
{topic}

Your original argument:
{pro_argument}

The CON side argued:
{con_argument}

Now give a strong rebuttal to the CON argument.

Rules:
- Directly address the CON's strongest points.
- Defend your original position.
- Identify weaknesses in the CON argument.
- Use logical reasoning.
- Do not simply repeat your opening argument.
- Keep the rebuttal under 200 words.
"""

    return generate_text(prompt)

def generate_con_rebuttal(topic, con_argument, pro_rebuttal):
    prompt = f"""
You are the CON debater in a formal debate.

Debate topic:
{topic}

Your original argument:
{con_argument}

The PRO side's rebuttal:
{pro_rebuttal}

Now give a strong rebuttal to the PRO side.

Rules:
- Directly respond to the PRO rebuttal.
- Defend the CON position.
- Identify weaknesses in the PRO reasoning.
- Use logical reasoning and relevant examples.
- Do not simply repeat your opening argument.
- Keep the rebuttal under 200 words.
"""

    return generate_text(prompt)

def judge_debate(topic, pro_argument, con_argument, pro_rebuttal, con_rebuttal):
    prompt = f"""
You are a neutral AI debate judge.

Debate topic:
{topic}

PRO opening argument:
{pro_argument}

CON opening argument:
{con_argument}

PRO rebuttal:
{pro_rebuttal}

CON rebuttal:
{con_rebuttal}

Evaluate the complete debate based on:

1. Logic
2. Argument strength
3. Relevance
4. Clarity
5. Rebuttal quality

Give each side a score out of 10 for every criterion.

Calculate the total score for each side.

Then provide:
- WINNER
- PRO total score
- CON total score
- Short explanation of your decision

Remain completely neutral.
"""

    return generate_text(prompt)


def run_debate(topic, rounds=1, judge_enabled=True):
    if not topic or not topic.strip():
        raise ValueError("A debate topic is required.")

    if rounds not in (1, 2):
        raise ValueError("Rounds must be either 1 or 2.")

    pro_argument = generate_pro_argument(topic)
    con_argument = generate_con_argument(topic)

    debate_rounds = [
        {
            "label": "Opening Argument",
            "pro": pro_argument,
            "con": con_argument,
        }
    ]

    pro_rebuttal = ""
    con_rebuttal = ""

    if rounds == 2:
        pro_rebuttal = generate_pro_rebuttal(
            topic,
            pro_argument,
            con_argument
        )

        con_rebuttal = generate_con_rebuttal(
            topic,
            con_argument,
            pro_rebuttal
        )

        debate_rounds.append(
            {
                "label": "Rebuttal",
                "pro": pro_rebuttal,
                "con": con_rebuttal,
            }
        )

    judge_result = None

    if judge_enabled:
        judge_result = judge_debate(
            topic,
            pro_argument,
            con_argument,
            pro_rebuttal or "No rebuttal round was requested.",
            con_rebuttal or "No rebuttal round was requested."
        )

    return {
        "topic": topic,
        "rounds": debate_rounds,
        "judge_result": judge_result,
    }
