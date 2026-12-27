from fastapi import FastAPI, HTTPException, Request, status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="FastAPI YT")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


posts: list[dict] = [
    {
        "id": 1,
        "author": {
            "id": 1,
            "username": "Corey Schafer",
            "image_path": "/static/profile_pics/default.jpg",
        },
        "title": "FastAPI is Awesome",
        "content": "This FastAPI crash course is awesome! So far it is super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": {
            "id": 2,
            "username": "Jane Doe",
            "image_path": "/static/profile_pics/default.jpg",
        },
        "title": "Python is Great for Web Development",
        "content": "Python is a great programming language for web development. FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]


@app.get("/home")
def home(requests: Request):
    return templates.TemplateResponse(
        requests, "home.html", {"posts": posts, "title": "WOW"}
    )


@app.get("/api/posts")
def returndata():
    return posts


@app.get("/api/posts/{id}")
def returnpost(id: int):
    for post in posts:
        if post["id"] == id:
            return post
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="resource not found !"
    )
