# Pydantic Part
from pydantic import BaseModel, Field, EmailStr


class UserSchema(BaseModel):
    fullname: str = Field(..., min_length=8)
    age: int = Field(..., gt=0)
    email: EmailStr
    password: str
    
class UserResponse(BaseModel):
    id: int
    fullname: str