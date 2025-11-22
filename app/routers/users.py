from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserOut, UserUpdate
from app.services.auth import get_current_user

router = APIRouter()

@router.get("/me", response_model=UserOut)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/me", response_model=UserOut)
async def update_me(update: UserUpdate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    if update.bio is not None:
        current_user.bio = update.bio
    if update.avatar_url is not None:
        current_user.avatar_url = update.avatar_url
    db.add(current_user)
    await db.commit()
    await db.refresh(current_user)
    return current_user

@router.get("/{username}", response_model=UserOut)
async def get_user(username: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(User.__table__.select().where(User.username == username))
    user = result.scalar()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
