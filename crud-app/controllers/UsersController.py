from pydantic import BaseModel
from passlib.context import CryptContext
import re


class UsersController:
        

    def validate_password_strength(self, password):
        errors = []
        
        if len(password) < 8:
            errors.append("Le mot de passe doit contenir au moins 8 caractères.")
        if not re.search(r"[A-Z]", password):
            errors.append("Le mot de passe doit contenir au moins une majuscule.")
        if not re.search(r"[a-z]", password):
            errors.append("Le mot de passe doit contenir au moins une minuscule.")
        if not re.search(r"\d", password):
            errors.append("Le mot de passe doit contenir au moins un chiffre.")
        if not re.search(r"[@$!%*?&]", password):
            errors.append("Le mot de passe doit contenir au moins un caractère spécial (@$!%*?&).")
        if not errors:
            return True, []
        return False, errors
    
    def hash_password(self, password) -> str:
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        return pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        return pwd_context.verify(plain_password, hashed_password)