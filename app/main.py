from fastapi import FastAPI  ## step-1 lIne(1-16)
from app.database.session import engine
from app.database.base import Base
from app.database.session import SessionLocal
from app.Api.router import api_router,auth_router
from app.Moudels.users.service import UserService
app=FastAPI(
    title ="Electronic Ecommerce Project",
    description="Backend API for an electronics e-commerce platform",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)
db=SessionLocal()
UserService(db).ensure_admin_user()

@app.get("/")
def home():
    return{
        "message":"Welcome to the Electronic Ecommerce Project API"
    }

app.include_router(api_router,prefix="/api/v1")