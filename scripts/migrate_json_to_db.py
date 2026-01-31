import json
from sqlmodel import Session
from db import engine
from schemas.models import User, Task

with open("users.json") as f:
    users = json.load(f)

with open("tasks.json") as f:
    tasks = json.load(f)

idmap = {}

with Session(engine) as session:
    for u in users:
        user = User(
            name=u["name"],
            role=u["role"],
            email=u["profile"]["email"],
            phone=u["profile"].get("phone")
        )
        session.add(user)
        session.commit()
        session.refresh(user)
        idmap[u["id"]] = user.id

    for t in tasks:
        task = Task(
            title=t["title"],
            description=t["description"],
            priority=t["priority"],
            status=t["status"],
            assigned_to=idmap.get(t["assigned_to"])
        )
        session.add(task)
        session.commit()

print("Done")