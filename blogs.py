class Blog:
    def __init__(self):
        self.posts = [
            {
                "id": 1,
                "author": "John Doe",
                "title": "First Post",
                "content": "This is my first post."
            },
            {
                "id": 2,
                "author": "Jane Smith",
                "title": "Second Post",
                "content": "Hello world, this is the second post."
            }
        ]
        self.next_id = 3

    def add_post(self, author: str, title: str, content: str) -> dict:
        new_post = {
            "id": self.next_id,
            "author": author,
            "title": title,
            "content": content
        }
        self.posts.append(new_post)
        self.next_id += 1
        return new_post

    def delete_post(self, post_id: int) -> bool:
        for post in self.posts:
            if post["id"] == post_id:
                self.posts.remove(post)
                return True
        return False

    def get_post_by_id(self, post_id: int) -> dict | None:
        for post in self.posts:
            if post["id"] == post_id:
                return post
        return None

    def update_post(self, post_id: int, author: str, title: str, content: str) -> bool:
        post = self.get_post_by_id(post_id)
        if post:
            post["author"] = author
            post["title"] = title
            post["content"] = content
            return True
        return False

    def get_all_posts(self) -> list:
        return self.posts
