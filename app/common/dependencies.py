from app.database.session import SessionLocal
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from sqlalchemy.orm import Session
from app.core.security import decode_access_token
from app.Moudels.users.repository import UserRepository


ouath2_schema=OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    token:str=Depends(ouath2_schema),
    db:Session=Depends(get_db)):

    payload=decode_access_token(token)
    subject=payload.get("sub")

    if subject is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token...."
        )

    user_id=int(subject)
    user=UserRepository(db).get_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User does not exist...."
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is not active...."
        )

    return user
    