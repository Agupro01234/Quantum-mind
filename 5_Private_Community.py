import streamlit as st
from modules.community import community_manager

st.set_page_config(
    page_title="Private Community | QuantumMind",
    page_icon="🌌",
    layout="wide"
)

st.title("🌌 QuantumMind Community")
st.caption("A space to share scientific ideas, discoveries, and research.")

st.markdown("---")

# COMMUNITY OVERVIEW
posts = community_manager.get_posts()

col1, col2 = st.columns(2)

col1.metric("Community Posts", len(posts))
col2.metric(
    "Unique Authors",
    len(set(post.get("author", "Anonymous") for post in posts))
)

st.markdown("---")

# CREATE POST
st.subheader("✍️ Share Your Research")

with st.form("community_post_form"):

    author = st.text_input(
        "Display Name",
        placeholder="Your display name"
    )

    title = st.text_input(
        "Post Title",
        placeholder="Example: My thoughts on quantum entanglement"
    )

    content = st.text_area(
        "Your Post",
        placeholder="Share your scientific idea or research..."
    )

    submitted = st.form_submit_button(
        "Publish Post",
        use_container_width=True
    )

    if submitted:

        if not author.strip() or not title.strip() or not content.strip():
            st.error("Please complete all fields.")

        else:
            success, result = community_manager.create_post(
                author.strip(),
                title.strip(),
                content.strip()
            )

            if success:
                st.success("Your post has been published!")
                st.rerun()
            else:
                st.error(str(result))

st.markdown("---")

# SEARCH POSTS
st.subheader("🔎 Explore Discussions")

search = st.text_input(
    "Search community posts",
    placeholder="Search titles or discussions..."
)

if search:
    displayed_posts = community_manager.search_posts(search)
else:
    displayed_posts = community_manager.get_posts()

# DISPLAY POSTS
if not displayed_posts:

    st.info("No community posts found. Be the first to share an idea!")

else:

    for post in reversed(displayed_posts):

        with st.container(border=True):

            st.subheader(post.get("title", "Untitled"))

            st.caption(
                f"Posted by {post.get('author', 'Anonymous')}"
            )

            st.write(post.get("content", ""))

            post_id = post.get("id")

            if post_id is not None:

                if st.button(
                    "Delete Post",
                    key=f"delete_{post_id}"
                ):

                    community_manager.delete_post(post_id)
                    st.success("Post deleted.")
                    st.rerun()

st.markdown("---")

st.info(
    "Community access is currently a prototype. "
    "Posts are stored in memory and are not persistent. "
    "Authentication, post ownership checks, and private access "
    "must be implemented before real members use this community."
)
