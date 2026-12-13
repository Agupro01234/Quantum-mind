import streamlit as st

st.set_page_config(
    page_title="Quantum Library | QuantumMind",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Quantum Library")
st.caption("Explore the foundations of quantum physics and modern science.")

st.markdown("---")

# SEARCH
search = st.text_input(
    "🔎 Search the Quantum Library",
    placeholder="Search concepts, equations, or topics..."
)

# LIBRARY CONTENT
library = [
    {
        "category": "Quantum Foundations",
        "title": "Quantum Superposition",
        "description": "A quantum system can exist in a combination of possible states until a measurement is made.",
        "equation": "|ψ⟩ = α|0⟩ + β|1⟩",
        "details": """
        Superposition is one of the central principles of quantum mechanics.

        A quantum state can be represented as a combination of basis states.
        The probability amplitudes determine the possible measurement outcomes.

        The normalization condition is:

        |α|² + |β|² = 1
        """
    },
    {
        "category": "Quantum Foundations",
        "title": "Quantum Entanglement",
        "description": "Two or more quantum systems can share a joint state that cannot be described independently.",
        "equation": "|ψ⟩ = (|00⟩ + |11⟩) / √2",
        "details": """
        Entanglement describes correlations between quantum systems.

        Measuring one part of an entangled system gives information
        about the outcomes of measurements on the other part.

        These correlations are stronger than those allowed by
        classical local hidden-variable theories.
        """
    },
    {
        "category": "Quantum Foundations",
        "title": "Quantum Tunneling",
        "description": "A quantum particle can have a nonzero probability of passing through a potential barrier.",
        "equation": "T ≈ e⁻²ᵏᴸ",
        "details": """
        Quantum tunneling occurs because quantum particles are described
        by wavefunctions.

        A wavefunction can extend into and beyond a potential barrier,
        allowing a nonzero transmission probability.
        """
    },
    {
        "category": "Quantum Mathematics",
        "title": "Schrödinger Equation",
        "description": "Describes how a quantum state changes over time.",
        "equation": "iℏ ∂ψ/∂t = Ĥψ",
        "details": """
        The time-dependent Schrödinger equation is fundamental
        to non-relativistic quantum mechanics.

        Here:
        - i is the imaginary unit.
        - ℏ is the reduced Planck constant.
        - ψ is the wavefunction.
        - Ĥ is the Hamiltonian operator.
        """
    },
    {
        "category": "Quantum Mathematics",
        "title": "Heisenberg Uncertainty Principle",
        "description": "Certain pairs of physical properties cannot both have arbitrarily precise values.",
        "equation": "Δx Δp ≥ ℏ / 2",
        "details": """
        The uncertainty principle places a fundamental limit
        on the simultaneous precision of position and momentum.

        This is an intrinsic feature of quantum mechanics,
        not simply a limitation of measuring equipment.
        """
    },
    {
        "category": "Quantum Mathematics",
        "title": "Planck-Einstein Relation",
        "description": "Relates the energy of a photon to its frequency.",
        "equation": "E = hf",
        "details": """
        The energy of a photon is proportional to its frequency.

        Here:
        - E is energy.
        - h is Planck's constant.
        - f is frequency.
        """
    },
    {
        "category": "Quantum Computing",
        "title": "Qubit",
        "description": "The basic unit of quantum information.",
        "equation": "|ψ⟩ = α|0⟩ + β|1⟩",
        "details": """
        A qubit is a two-level quantum system.

        Its state can be represented as a combination
        of the computational basis states |0⟩ and |1⟩.

        Measurement probabilities are determined by
        the squared magnitudes of the amplitudes.
        """
    },
    {
        "category": "Quantum Computing",
        "title": "Quantum Gates",
        "description": "Operations that transform quantum states.",
        "equation": "X = [[0, 1], [1, 0]]",
        "details": """
        Quantum gates are mathematical operations
        represented by unitary matrices.

        The Pauli-X gate exchanges the computational
        basis states |0⟩ and |1⟩.
        """
    }
]

# FILTER CONTENT
if search:
    filtered_library = [
        item for item in library
        if search.lower() in item["title"].lower()
        or search.lower() in item["description"].lower()
        or search.lower() in item["category"].lower()
        or search.lower() in item["details"].lower()
    ]
else:
    filtered_library = library

# CATEGORY COUNTS
col1, col2, col3 = st.columns(3)

col1.metric("Total Topics", len(library))
col2.metric("Search Results", len(filtered_library))
col3.metric(
    "Categories",
    len(set(item["category"] for item in library))
)

st.markdown("---")

# CATEGORY FILTER
categories = ["All"] + sorted(
    set(item["category"] for item in library)
)

selected_category = st.selectbox(
    "Filter by Category",
    categories
)

if selected_category != "All":
    filtered_library = [
        item for item in filtered_library
        if item["category"] == selected_category
    ]

# DISPLAY TOPICS
st.subheader("Explore Scientific Concepts")

if not filtered_library:
    st.warning("No matching topics found.")

else:
    for item in filtered_library:

        with st.expander(
            f"{item['title']} — {item['category']}"
        ):

            st.write(item["description"])

            st.markdown("**Key Equation**")

            st.code(item["equation"])

            st.markdown("**Detailed Explanation**")

            st.markdown(item["details"])

st.markdown("---")

st.info(
    "Quantum Library is an educational reference. "
    "Always consult textbooks and scientific publications "
    "for deeper study."
)
