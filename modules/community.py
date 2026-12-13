
from datetime import datetime


class QuantumCommunity:
    def __init__(self):
        self.posts = []

    def create_post(self, username, title, content):
        if not username or not title or not content:
            return False

        post = {
            "id": len(self.posts) + 1,
            "username": username,
            "title": title,
            "content": content,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.posts.append(post)
        return True

    def get_posts(self):
        return sorted(
            self.posts,
            key=lambda post: post["timestamp"],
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
