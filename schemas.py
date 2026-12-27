from pydantic import BaseModel, ConfigDict, Field


class PostCreate(BaseModel):
    author: str = Field(min_length=1)
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)


class PostResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: int
    author: str
    title: str
    content: str
    date_posted: str
