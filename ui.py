from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="MoodBot AI",
    page_icon="🤖",
    layout="centered"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 17px;
    margin-bottom: 30px;
}

.mode-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 15px;
}

.chat-user {
    background: #2563eb;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    margin: 10px 0;
    margin-left: 20%;
}

.chat-bot {
    background: #334155;
    padding: 12px 18px;
    border-radius: 18px 18px 18px 4px;
    margin: 10px 20% 10px 0;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🤖 MoodBot AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A small AI chatbot with different personalities powered by Mistral</div>',
    unsafe_allow_html=True
)


# ---------------- MODEL ----------------

chat_model = init_chat_model(
    model="mistral-small-latest",
    temperature=0.5
)


# ---------------- SESSION STATE ----------------

if "message" not in st.session_state:
    st.session_state.message = None

if "mode" not in st.session_state:
    st.session_state.mode = None


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🎭 Choose Your Bot")

    choice = st.radio(
        "Select personality:",
        [
            "😡 Angry Bot",
            "😢 Sad Bot",
            "😊 Happy Bot",
            "🧭 Guider Bot"
        ]
    )

    st.markdown("---")

    if choice == "😡 Angry Bot":
        selected_choice = 1
        mode = "angry"

    elif choice == "😢 Sad Bot":
        selected_choice = 2
        mode = "sad , give ans in sad way "

    elif choice == "😊 Happy Bot":
        selected_choice = 3
        mode = "happy"

    else:
        selected_choice = 4
        mode = "guider"


    if st.button("✨ Start / Change Bot", use_container_width=True):

        st.session_state.mode = mode

        system_message = SystemMessage(content=mode)

        st.session_state.message = [system_message]

        st.success("Bot personality updated!")


    st.markdown("---")

    st.markdown("### Current Mode")

    if st.session_state.mode:
        st.info(st.session_state.mode)
    else:
        st.info("Choose a personality and start the bot.")


    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.message = None
        st.rerun()


# ---------------- INITIAL MESSAGE ----------------

if st.session_state.message is None:

    st.markdown(
        """
        <div class="mode-card">
        <h3>👋 Welcome to MoodBot!</h3>
        <p>Select a personality from the sidebar and click 
        <b>Start / Change Bot</b> to begin chatting.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------- CHAT HISTORY ----------------

if st.session_state.message:

    for msg in st.session_state.message:

        if isinstance(msg, HumanMessage):

            st.markdown(
                f"""
                <div class="chat-user">
                <b>🧑 You</b><br>
                {msg.content}
                </div>
                """,
                unsafe_allow_html=True
            )

        elif isinstance(msg, AIMessage):

            st.markdown(
                f"""
                <div class="chat-bot">
                <b>🤖 Bot</b><br>
                {msg.content}
                </div>
                """,
                unsafe_allow_html=True
            )


# ---------------- CHAT INPUT ----------------

if st.session_state.message:

    user_input = st.chat_input(
        "Type your message here..."
    )

    if user_input:

        if user_input == "0":
            st.session_state.message = None
            st.rerun()

        else:

            # Same logic as your original code
            st.session_state.message.append(
                HumanMessage(content=user_input)
            )

            with st.spinner("🤖 Bot is thinking..."):

                bot_input = chat_model.invoke(
                    st.session_state.message
                )

            st.session_state.message.append(
                AIMessage(content=bot_input.content)
            )

            st.rerun()