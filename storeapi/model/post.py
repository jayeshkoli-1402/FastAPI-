from pydantic import BaseModel


class UserPostIn(BaseModel):
    body: str


class Post(UserPostIn):
    id: int


class CommentIn(BaseModel):
    body: str
    Post_id: int


class Comment(CommentIn):
    id: int
