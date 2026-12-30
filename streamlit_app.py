
import streamlit as st
from app.debate_engine import DebateEngineError, run_debate

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Debate Arena",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #0b0b14;
    color: #f5f5f7;
}

[data-testid="stSidebar"] {
    background: #131321;
    border-right: 1px solid #292941;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #a1a1b5;
    font-size: 17px;
    margin-bottom: 25px;
}

.agent-card {
    background: #171729;
    border: 1px solid #343451;
    border-radius: 16px;
    padding: 22px;
    min-height: 180px;
    margin-bottom: 15px;
}

.pro-card {
    border-top: 4px solid #60a5fa;
}

.con-card {
    border-top: 4px solid #f87171;
}

.judge-card {
    background: #1c1930;
    border: 1px solid #7654b5;
    border-radius: 16px;
    padding: 25px;
    margin-top: 20px;
}

.section-label {
    color: #a78bfa;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
}

.footer {
    text-align: center;
    color: #77778d;
    padding: 25px 0;
    font-size: 13px;
}

.stButton > button {
    background: linear-gradient(90deg, #7652d5, #4c78db);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 45px;
}

.stButton > button:hover {
    border: 1px solid #a78bfa;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## ⚙️ Debate Settings")

    st.caption("Customize your AI debate experience.")

    rounds = st.selectbox(
        "Number of rounds",
        [1, 2],
        index=1
    )

    judge_enabled = st.checkbox(
        "⚖️ Enable AI Judge",
        value=True
    )

    st.divider()

    st.markdown("### 🤖 AI Agents")

    st.info("🔵 PRO Agent\n\nSupports the debate topic.")

    st.info("🔴 CON Agent\n\nChallenges the debate topic.")

    st.divider()

    st.caption("⚔️ AI Debate Arena")
    st.caption("Powered by Google Gemini")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">⚔️ AI DEBATE ARENA</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Multi-Agent LLM Debate System | Watch AI agents '
    'challenge ideas and evaluate arguments.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# DEBATE INPUT
# --------------------------------------------------

st.markdown("### 🎯 Start a New Debate")

st.write(
    "Enter a topic and watch two AI agents argue from opposite perspectives."
)

topic = st.text_input(
    "Debate Topic",
    placeholder="e.g. Should Artificial Intelligence replace human programmers?"
)

start_debate = st.button(
    "🚀 Start AI Debate",
    use_container_width=True
)

# --------------------------------------------------
# RUN DEBATE
# --------------------------------------------------

if start_debate:

    if not topic.strip():

        st.warning("Please enter a debate topic first.")

    else:

        try:

            with st.spinner(
                "🤖 AI agents are preparing their arguments..."
            ):

                debate = run_debate(
                    topic,
                    rounds=rounds,
                    judge_enabled=judge_enabled
                )

            st.success("Debate completed successfully!")

            st.divider()

            # DEBATE TOPIC

            st.markdown("### 📌 Debate Topic")

            st.info(topic)

            # DEBATE ROUNDS

            for debate_round in debate["rounds"]:

                st.markdown(
                    f"## 🗣️ {debate_round['label']}"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown(
                        '<div class="agent-card pro-card">'
                        '<h3>🔵 PRO AGENT</h3>'
                        '<p>Arguments supporting the topic</p>'
                        '</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(debate_round["pro"])

                with col2:

                    st.markdown(
                        '<div class="agent-card con-card">'
                        '<h3>🔴 CON AGENT</h3>'
                        '<p>Arguments opposing the topic</p>'
                        '</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(debate_round["con"])

                st.divider()

            # AI JUDGE

            if debate["judge_result"]:

                st.markdown(
                    '<div class="judge-card">'
                    '<h2>⚖️ AI JUDGE VERDICT</h2>'
                    '<p>Final evaluation of both AI agents</p>'
                    '</div>',
                    unsafe_allow_html=True
                )

                st.markdown(debate["judge_result"])

            elif judge_enabled:

                st.info("The AI judge did not return a verdict.")

            else:

                st.info("AI judging was disabled for this debate.")

        except DebateEngineError as error:

            st.error(f"Debate Engine Error: {error}")

        except ValueError as error:

            st.warning(str(error))

        except Exception as error:

            st.error(f"Something went wrong: {error}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    '<div class="footer">'
    '⚔️ AI Debate Arena | Multi-Agent AI System<br>'
    'Built with Python, Streamlit and Google Gemini'
    '</div>',
    unsafe_allow_html=True
)
