from typing import Optional, List, Literal
from sqlmodel import SQLModel, Field, Relationship


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    role: Literal["admin", "manager", "team member"]
    email: str
    phone: Optional[str] = None

    tasks: List["Task"] = Relationship(back_populates="assignee")


class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    priority: Literal["low", "medium", "high"]
    status: str

    assigned_to: Optional[int] = Field(default=None, foreign_key="user.id")
    assignee: Optional[User] = Relationship(back_populates="tasks")
