import streamlit as st
from pathlib import Path

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="QuantumMind QuantumSpace",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# CUSTOM STYLING
# -----------------------------
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 20%, #182c55 0%, transparent 35%),
        radial-gradient(circle at 85% 75%, #321b50 0%, transparent 35%),
        linear-gradient(135deg, #050816, #0b1024 55%, #080616);
    color: #f4f5ff;
}

[data-testid="stSidebar"] {
    background: rgba(9, 15, 35, 0.96);
    border-right: 1px solid rgba(130, 150, 255, 0.2);
}

h1, h2, h3 {
    color: #ffffff;
}

.hero {
    padding: 55px 35px;
    border: 1px solid rgba(150, 170, 255, 0.25);
    border-radius: 24px;
    background: linear-gradient(
        120deg,
        rgba(35, 55, 110, 0.65),
        rgba(65, 35, 105, 0.45)
    );
    text-align: center;
    box-shadow: 0 0 45px rgba(90, 110, 255, 0.12);
}

.hero h1 {
    font-size: 3.2rem;
    letter-spacing: 2px;
}

.hero p {
    color: #c6cce9;
    font-size: 1.1rem;
}

.feature {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(160,170,255,0.16);
    border-radius: 18px;
    padding: 22px;
    min-height: 170px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.markdown("## ⚛️ QuantumMind")
    st.caption("QUANTUMSPACE")
    st.divider()

    st.markdown("### Navigation")
    st.write("Use the pages on the left to explore QuantumMind.")

    st.divider()
    st.caption("Private Research Environment")
    st.caption("Version 1.0")

# -----------------------------
# HOME PAGE
# -----------------------------
st.markdown("""
<div class="hero">
    <h1>QUANTUMMIND</h1>
    <p>Welcome to QuantumSpace</p>
    <p>
        Explore quantum physics, investigate scientific ideas,
        and develop your own research.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.subheader("Your Quantum Research Universe")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature">
        <h3>🔬 Research Lab</h3>
        <p>Explore questions, develop hypotheses, and organize research.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature">
        <h3>🧠 AI Assistant</h3>
        <p>Get help understanding complex scientific concepts.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature">
        <h3>📚 Quantum Library</h3>
        <p>Build your collection of quantum physics resources.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.subheader("Research Mission")

st.info(
    "QuantumMind QuantumSpace is designed to make advanced "
    "scientific exploration accessible, organized, and collaborative."
)

st.caption("QuantumMind QuantumSpace © 2026")
