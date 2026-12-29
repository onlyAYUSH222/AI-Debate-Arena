import streamlit as st
from app.debate_engine import DebateEngineError, run_debate

st.set_page_config(
    page_title="AI Debate Arena",
    page_icon="⚔️",
    layout="wide"
)

st.title("⚔️ AI Debate Arena")
st.markdown(
    "### 🤖 Multi-Agent LLM Debate System\n"
    "Watch two AI agents debate a topic and let an AI judge decide the winner."
)

st.divider()

with st.sidebar:
    st.header("⚙️ Debate Settings")

    st.write("Configure your debate before starting.")

    rounds = st.selectbox(
        "Number of rounds",
        [1, 2],
        index=1
    )

    judge_enabled = st.checkbox(
        "Enable AI Judge",
        value=True
    )

    st.divider()

    st.caption("AI Debate Arena")
    st.caption("Powered by Gemini LLM")

topic = st.text_input(
    "Enter your debate topic",
    placeholder="e.g. Should AI replace human programmers?"
)

start_debate = st.button("🚀 Start Debate")

if start_debate:

    if not topic:
        st.warning("Please enter a debate topic.")

    else:
        st.info("Debate started...")

        try:
            debate = run_debate(
                topic,
                rounds=rounds,
                judge_enabled=judge_enabled
            )
        except DebateEngineError as error:
            st.error(str(error))
        except ValueError as error:
            st.warning(str(error))
        else:
            st.divider()

            for debate_round in debate["rounds"]:
                st.header(f"🔵 PRO - {debate_round['label']}")
                st.write(debate_round["pro"])

                st.header(f"🔴 CON - {debate_round['label']}")
                st.write(debate_round["con"])

            if debate["judge_result"]:
                st.divider()

                st.header("⚖️ AI Judge")
                st.write(debate["judge_result"])
