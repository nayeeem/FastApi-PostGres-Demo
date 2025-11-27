from sqlmodel import Field # type: ignore

from app.model.base_model import BaseModel


class Tag(BaseModel, table=True): # pyright: ignore[reportGeneralTypeIssues, reportCallIssue]
    user_token: str = Field()

    name: str = Field(unique=True)
    description: str = Field(default=None, nullable=True)
