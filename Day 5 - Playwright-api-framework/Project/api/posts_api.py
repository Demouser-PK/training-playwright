"""Posts API client (Lab 11)."""


class PostsAPI:
    def __init__(self, request_context):
        self.request_context = request_context

    def get_post_by_id(self, post_id):
        return self.request_context.get(f"/posts/{post_id}")

    def get_all_posts(self):
        return self.request_context.get("/posts")

    def create_post(self, payload):
        return self.request_context.post("/posts", data=payload)
