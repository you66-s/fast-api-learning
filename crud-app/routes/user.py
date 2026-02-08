from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from config.session import SessionLocal
from schemes.user import UserModel, UserResponse
from config.schemes import UserTable
from controllers.UsersController import UsersController

# TODO: refactor all this endpoints to models file

user_route = APIRouter(
    prefix="/api/v1/user"
)

def get_db():
    session_local = SessionLocal()
    with session_local.start_session() as db:
        yield db

@user_route.post("/create-user")
async def create_user(user: UserModel, db: Session = Depends(get_db)):
    user_controller = UsersController()
    pass_validation, errors = user_controller.validate_password_strength(password=user.password)
    if pass_validation: 
        hashed_password = user_controller.hash_password(password=user.password)
        new_user = UserTable(
            fullname=user.fullname,
            age=user.age,
            email=user.email,
            password=hashed_password
        )
        try:
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            return JSONResponse(
                status_code=status.HTTP_201_CREATED,
                content={
                    "message": "User created succesfully"
                }
            )
        except IntegrityError as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists"
            )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=errors
        )

@user_route.get("/get-user/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserTable).filter(UserTable.id == user_id).first()
    
    if user is None:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@user_route.put('/update-user/')
async def update_user(user_id, new_user: UserModel, db: Session = Depends(get_db)):
    user = db.query(UserTable).filter(UserTable.id == user_id).first()
    if user is None:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    user_controller = UsersController()
    pass_validation, errors = user_controller.validate_password_strength(password=new_user.password)
        
    if pass_validation:
        hashed_password = user_controller.hash_password(password=new_user.password)
        try:
            user.fullname = new_user.fullname
            user.age = new_user.age
            user.email = new_user.email
            user.password = hashed_password
            db.commit()
            db.refresh(user)
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={
                    "data": user
                }
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_304_NOT_MODIFIED,
                detail=str(e)
            )
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=errors
    )
    
@user_route.delete('/delete-user/')
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserTable).filter(UserTable.id == user_id).first()
    if user is None:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    try:
        db.delete(user)
        db.commit()
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "message": "user deleted succesfully"
            }
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )