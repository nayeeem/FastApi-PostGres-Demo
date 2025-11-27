from sqlmodel import Field # type: ignore

from app.model.base_model import BaseModel


class Post(BaseModel, table=True): # pyright: ignore[reportGeneralTypeIssues, reportCallIssue]
    user_token: str = Field()

    title: str = Field(default=None, nullable=True)
    content: str = Field(default=None, nullable=True)
    is_published: bool = Field(default=False)
