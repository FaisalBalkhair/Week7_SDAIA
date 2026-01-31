from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from schemas.models import UserCreate, User
from db import get_session

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
async def get_users(session: Session = Depends(get_session)):
    users = session.exec(select(User)).all()
    result = []
    for u in users:
        result.append({
            "id": u.id,
            "name": u.name,
            "role": u.role,
            "profile": {"email": u.email, "phone": u.phone}
        })
    return result


@router.post("/")
async def create_user(user: UserCreate, session: Session = Depends(get_session)):
    db_user = User(
        name=user.name, 
        role=user.role, 
        email=user.profile.email, 
        phone=user.profile.phone
        )
    
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return {
        "id": db_user.id,
        "name": db_user.name,
        "role": db_user.role,
        "profile": {"email": db_user.email, "phone": db_user.phone}
    }
