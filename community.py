from datetime import datetime


class QuantumCommunity:

    def __init__(self):
        self.posts = []

    def create_post(self, username, title, content):

        if not username.strip():
            return False, "Username is required."

        if not title.strip():
            return False, "Post title is required."

        if not content.strip():
            return False, "Post content is required."

        post = {
            "id": len(self.posts) + 1,
            "username": username,
            "title": title,
            "content": content,
            "created": datetime.now().strftime(
                "%Y-%m-%d %H:%M"
            )
        }

        self.posts.append(post)

        return True, post

    def get_posts(self):

        return sorted(
            self.posts,
            key=lambda post: post["created"],
            reverse=True
        )

    def search_posts(self, keyword):

        keyword = keyword.lower()

        return [
            post for post in self.posts
            if keyword in post["title"].lower()
            or keyword in post["content"].lower()
        ]

    def delete_post(self, post_id):

        for post in self.posts:

            if post["id"] == post_id:
                self.posts.remove(post)
                return True

        return False


community = QuantumCommunity()
community_manager = community
