from pydantic import BaseModel, Field

class Task(BaseModel):
    titre: str = Field(..., min_length=8, max_length=255)
    description: str = Field(..., min_length=1)
    status: str 
    user_id: int
    
    
class TaskResponse(BaseModel):  # define response models explicitly
    titre: str
    status: str