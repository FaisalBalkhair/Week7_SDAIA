from pydantic import BaseModel, Field, field_validator
from typing import Literal, Annotated, Optional, List, Literal
from sqlmodel import SQLModel, Field, Relationship


class Profile(BaseModel):
    email: str
    phone: str | None = None

class UserCreate(BaseModel):
    name: str
    role: Literal["admin", "manager", "team member"]
    profile: Profile


class TaskCreate(BaseModel):
    title: str
    description: str
    priority: Annotated[Literal["low", "medium", "high"], Field(description="Priority level: low, medium, or high")]# annotate[type, metadata info about the type]
    status: str
    assigned_to: int | None = None

    @field_validator('title')
    @classmethod
    def title_must_be_capitalized(cls, v: str) -> str:
        if not v[0].isupper():
            raise ValueError('Title must be capitalized')
        return v
    




class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    role: str
    email: str
    phone: Optional[str] = None

    tasks: List["Task"] = Relationship(back_populates="assignee")


class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    priority: str
    status: str

    assigned_to: Optional[int] = Field(default=None, foreign_key="user.id")
    assignee: Optional[User] = Relationship(back_populates="tasks")
