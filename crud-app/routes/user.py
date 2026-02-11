from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from config.session import SessionLocal
from schemes.user import UserSchema, UserResponse
from models.UserModel import UserModel
from controllers.UsersController import UsersController

# TODO: refactor all this endpoints to models file

user_route = APIRouter(
    prefix="/api/v1/user"
)

controller = UsersController()

def get_db():
    session_local = SessionLocal()
    with session_local.start_session() as db:
        yield db


@user_route.post("/create-user")
async def create_user(user: UserSchema, db: Session = Depends(get_db)):
    user_model = UserModel(db=db)
    user_creation, creation_message =  user_model.create_user(user=user, controller=controller)
    if user_creation:
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "message": creation_message
            }
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=creation_message
        )


@user_route.get("/get-user/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user_model = UserModel(db=db)
    user, message =  user_model.get_user(user_id=user_id)
    
    if user is None:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=message
        )
    return user


@user_route.put('/update-user/')
async def update_user(user_id: int, new_user: UserSchema, db: Session = Depends(get_db)):
    user_model = UserModel(db=db)
    update, message = user_model.update_user(user_id=user_id, new_user=new_user, controller=controller)
    if update is None:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    if update:
        return JSONResponse(
            status_code=status.HTTP_202_ACCEPTED,
            content={
                "message": message
            }
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )
        

@user_route.delete('/delete-user/')
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_model = UserModel(db=db)
    delete, message = user_model.delete_user(user_id=user_id)
    if delete is None:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    if delete:
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "message": message
            }
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )