from fastapi import APIRouter, HTTPException

from storeapi.model.post import Comment, CommentIn, Post, UserPostIn

router = APIRouter()


Posts = {}
Comments = {}


@router.post("/create_post", response_model=Post)
def createpost(post: UserPostIn):
    data = post.model_dump()
    idno = len(Posts)
    new_post = {**data, "id": idno}
    Posts[idno] = new_post
    return new_post


@router.post("/create_comment", response_model=Comment)
def createcomment(comment: CommentIn):
    if comment.Post_id not in Posts:
        raise HTTPException(status_code=404, detail="Post Not found")
    data = comment.model_dump()
    idco = len(Comments)

    new_comment = {**data, "id": idco}
    Comments[idco] = new_comment

    return new_comment


@router.get("/Posts")
def getposts():
    return Posts


@router.get("/Comments")
def getcomments():
    return Comments


@router.get(f"/Comment/{id}")
def getcommentbyid(id: int):
    return Comments[id]


@router.get(f"/Post/{id}/comments")
def getallcommentsbypostid(id: int):
    return [comment for comment in Comments.values() if comment["Post_id"] == id]
