import streamlit as st
from modules.ai_engine import quantum_ai

st.set_page_config(
    page_title="AI Assistant | QuantumMind",
    page_icon="🧠",
    layout="wide"
)

# -------------------------------
# HEADER
# -------------------------------

st.title("🧠 QuantumMind AI Assistant")
st.caption(
    "Explore quantum physics, mathematics, and scientific research "
    "with your AI research companion."
)

st.markdown("---")

# -------------------------------
# SESSION HISTORY
# -------------------------------

if "quantum_conversation" not in st.session_state:
    st.session_state.quantum_conversation = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = ""

# -------------------------------
# SIDEBAR
# -------------------------------

with st.sidebar:
    st.subheader("🧠 Assistant Controls")

    if st.button("New Conversation", use_container_width=True):
        st.session_state.quantum_conversation = []
        st.rerun()

    st.markdown("---")

    st.caption("Suggested research topics")

    suggestions = [
        "Explain quantum entanglement.",
        "What is quantum superposition?",
        "How does quantum tunneling work?",
        "Explain the Schrödinger equation.",
        "What is the relationship between gravity and quantum mechanics?"
    ]

    for suggestion in suggestions:
        if st.button(suggestion, use_container_width=True):
            st.session_state.pending_question = suggestion

# -------------------------------
# DISPLAY CONVERSATION
# -------------------------------

for message in st.session_state.quantum_conversation:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------------------
# QUESTION INPUT
# -------------------------------

question = st.chat_input(
    "Ask QuantumMind anything about quantum physics..."
)

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = ""

# -------------------------------
# AI RESPONSE
# -------------------------------

if question:

    st.session_state.quantum_conversation.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("QuantumMind is thinking..."):

            try:
                history = st.session_state.quantum_conversation[:-1]

                response = quantum_ai.ask(
                    question,
                    conversation=history
                )

                st.markdown(response)

                st.session_state.quantum_conversation.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception:
                st.error(
                    "Something went wrong. Please try again."
                )

st.markdown("---")

st.caption(
    "QuantumMind AI is a learning and research assistant. "
    "Always verify scientific claims using reliable sources."
)
