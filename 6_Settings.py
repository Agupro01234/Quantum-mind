
import streamlit as st

st.set_page_config(
    page_title="Settings | QuantumMind",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ QuantumMind Settings")
st.caption("Customize your QuantumMind QuantumSpace experience.")

st.markdown("---")

# SESSION SETTINGS
if "quantum_settings" not in st.session_state:
    st.session_state.quantum_settings = {
        "display_name": "",
        "theme": "Dark",
        "ai_detail": "Detailed",
        "show_tips": True,
        "save_history": True
    }

settings = st.session_state.quantum_settings

# ACCOUNT PREFERENCES
st.subheader("👤 Account Preferences")

display_name = st.text_input(
    "Preferred Display Name",
    value=settings["display_name"],
    placeholder="Enter your display name"
)

st.markdown("---")

# APPEARANCE
st.subheader("🎨 Appearance")

theme = st.selectbox(
    "Interface Theme",
    ["Dark", "Light", "System Default"],
    index=["Dark", "Light", "System Default"].index(settings["theme"])
)

st.caption(
    "Your selected theme preference is stored for this session. "
    "Applying a full application-wide theme will require additional integration."
)

st.markdown("---")

# AI PREFERENCES
st.subheader("🧠 AI Assistant Preferences")

ai_detail = st.selectbox(
    "Explanation Detail",
    ["Simple", "Balanced", "Detailed", "Advanced"],
    index=["Simple", "Balanced", "Detailed", "Advanced"].index(
        settings["ai_detail"]
    )
)

st.markdown("---")

# WORKSPACE PREFERENCES
st.subheader("🔬 Research Workspace")

show_tips = st.checkbox(
    "Show helpful learning tips",
    value=settings["show_tips"]
)

save_history = st.checkbox(
    "Keep conversation history during my session",
    value=settings["save_history"]
)

st.markdown("---")

# SAVE SETTINGS
if st.button("💾 Save Settings", use_container_width=True):

    st.session_state.quantum_settings = {
        "display_name": display_name.strip(),
        "theme": theme,
        "ai_detail": ai_detail,
        "show_tips": show_tips,
        "save_history": save_history
    }

    st.success("Your settings have been saved for this session!")

# RESET SETTINGS
if st.button("Reset to Defaults", use_container_width=True):

    st.session_state.quantum_settings = {
        "display_name": "",
        "theme": "Dark",
        "ai_detail": "Detailed",
        "show_tips": True,
        "save_history": True
    }

    st.rerun()

st.markdown("---")

# APPLICATION INFORMATION
st.subheader("ℹ️ About QuantumMind")

st.write("**Application:** QuantumMind QuantumSpace")
st.write("**Version:** 1.0.0")
st.write("**Platform:** Streamlit")
st.write("**Purpose:** Quantum physics learning and scientific research")

st.caption(
    "QuantumMind QuantumSpace | Built for scientific discovery."
)
