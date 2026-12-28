from fastapi import APIRouter, HTTPException, Request, status
from fastapi.templating import Jinja2Templates

from schemas.schemas import PostCreate, PostResponce

router = APIRouter(tags=["router"])
templates = Jinja2Templates(directory="templates")
import json

# TEMP Data  ---------------------------------------------------------------------------


with open("data/database.json", "r") as f:
    data = json.load(f)


# posts: list[dict] = [
#     {
#         "id": 1,
#         "author": "Corey Schafer",
#         "title": "FastAPI is Awesome",
#         "content": "This framework is really easy to use and super fast.",
#         "date_posted": "April 20, 2025",
#     },
#     {
#         "id": 2,
#         "author": "Jane Doe",
#         "title": "Python is Great for Web Development",
#         "content": "Python is a great language for web development, and FastAPI makes it even better.",
#         "date_posted": "April 21, 2025",
#     },
# ]


# Get methods  ---------------------------------------------------------------------------

# Templates ---------------------------------------------------------------------------


@router.get("/", include_in_schema=False, name="home")
@router.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": data, "title": "Home"},
    )


@router.get("/posts/{post_id}", include_in_schema=False)
def post_page(request: Request, post_id: int):
    for post in data:
        if post.get("id") == post_id:
            title = post["title"][:50]
            return templates.TemplateResponse(
                request,
                "post.html",
                {"post": post, "title": title},
            )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


# Raw Routing ---------------------------------------------------------------------------


@router.get("/api/posts", response_model=list[PostResponce])
def get_posts():
    return data


@router.get("/api/posts/{post_id}", response_model=PostResponce)
def get_post(post_id: int):
    for post in data:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


# POST methods ---------------------------------------------------------------------------


@router.post(
    "/api/posts", response_model=PostResponce, status_code=status.HTTP_201_CREATED
)
def create_post(post: PostCreate):
    post_id = max(p["id"] for p in data) + 1 if data else 1
    new_post = {
        "id": post_id,
        "author": post.author,
        "title": post.title,
        "content": post.content,
        "date_posted": "28/12/2026",
    }
    data.append(new_post)
    with open("data/database.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    return new_post
