import streamlit as st
from modules.user_profiles import user_profiles

st.set_page_config(
    page_title="My Account | QuantumMind",
    page_icon="👤",
    layout="wide"
)

st.title("👤 My Account")
st.caption("Manage your QuantumMind profile.")

st.markdown("---")

# SESSION PROFILE
if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None

user = st.session_state.logged_in_user

if user is None:
    st.info(
        "You are not logged in yet. "
        "Account registration and login will be connected here."
    )

    st.subheader("Profile Preview")

    st.text_input("Username", disabled=True)
    st.text_input("Display Name", disabled=True)

else:
    username = user.get("username", "")

    profile = user_profiles.get_profile(username)

    if profile is None:
        st.warning("Your profile could not be found.")
        st.stop()

    profile_id, profile_username, display_name, created_at = profile

    st.subheader("Profile Information")

    col1, col2 = st.columns(2)

    with col1:
        st.text_input(
            "Username",
            value=profile_username,
            disabled=True
        )

    with col2:
        st.text_input(
            "Account Created",
            value=str(created_at),
            disabled=True
        )

    st.markdown("---")

    st.subheader("Update Display Name")

    with st.form("profile_update_form"):

        new_display_name = st.text_input(
            "Display Name",
            value=display_name or ""
        )

        submitted = st.form_submit_button(
            "Save Profile",
            use_container_width=True
        )

        if submitted:

            if not new_display_name.strip():
                st.error("Display name cannot be empty.")

            else:
                updated = user_profiles.update_display_name(
                    username,
                    new_display_name.strip()
                )

                if updated:
                    st.success("Profile updated successfully!")
                    st.rerun()
                else:
                    st.error("Unable to update your profile.")

    st.markdown("---")

    st.subheader("Account Session")

    if st.button("Log Out", use_container_width=True):
        st.session_state.logged_in_user = None
        st.rerun()

st.markdown("---")

st.caption("QuantumMind QuantumSpace | Account Center")
