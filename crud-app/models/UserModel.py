from schemes.user import UserSchema
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from config.schemes import UserTable
from controllers.UsersController import UsersController


class UserModel:
    
    def __init__(self, db: Session):
        self.db = db
        
    def create_user(self, user: UserSchema, controller: UsersController):
        valid, errors = controller.validate_password_strength(password=user.password)
        if valid: 
            hashed_password = controller.hash_password(password=user.password)
            new_user = UserTable(
                fullname=user.fullname,
                age=user.age,
                email=user.email,
                password=hashed_password
            )
            try:
                self.db.add(new_user)
                self.db.commit()
                self.db.refresh(new_user)
                return True, "new user created successfully"
            except IntegrityError as e:
                self.db.rollback()
                return False, f"Email already exists"
        else:
            return False, errors
        
    def get_user(self, user_id: int):
        user = self.db.query(UserTable).filter(UserTable.id == user_id).first()
        if user is None:
            return None, f"User not found"
        
        return user, "User found"
        
    def update_user(self, user_id: int, new_user: UserSchema, controller: UsersController):
        user = self.db.query(UserTable).filter(UserTable.id == user_id).first()
        if user is None:
            return None, f"User not found"
        
        valid, errors = controller.validate_password_strength(password=new_user.password)
            
        if valid:
            hashed_password = controller.hash_password(password=new_user.password)
            try:
                user.fullname = new_user.fullname
                user.age = new_user.age
                user.email = new_user.email
                user.password = hashed_password
                self.db.commit()
                self.db.refresh(user)
                return True, f"User updated successfully"
            except Exception as e:
                self.db.rollback()
                return False, f"Failed to update user: {str(e)}"
        return False, errors
        
    def delete_user(self, user_id: int):
        user = self.db.query(UserTable).filter(UserTable.id == user_id).first()
        if user is None:
            return None, f"User not found"
        try:
            self.db.delete(user)
            self.db.commit()
            return True, "User deleted successfully"
        except Exception as e:
            self.db.rollback()
            return False, f"Failed to update the user: {str(e)}"