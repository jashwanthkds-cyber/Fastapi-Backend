from pydantic import BaseModel,EmailStr,Field

class RegisterRequest(BaseModel):
    full_name: str=Field(min_length=1,max_length=150, description="Full name of the user")
    email:EmailStr
    password: str=Field(min_length=8,max_length=12,description="password of the user")


class LoginRequest(BaseModel):
     email: EmailStr
     password: str