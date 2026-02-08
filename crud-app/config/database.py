import os
from sqlalchemy import create_engine, URL
from .base import Base
from dotenv import load_dotenv
load_dotenv()

class Database:
    USERNAME = os.getenv("DATABASE_USER_NAME")
    PASSWORD = os.getenv("DATABASE_PASSWORD")
    HOST_NAME = os.getenv("DATABASE_HOST_NAME")
    DB_NAME = os.getenv("DATABASE_NAME")
        
    def create_db_url(self) -> URL:
        try:
            url = URL.create(
                drivername="mysql+pymysql",
                username=Database.USERNAME,
                password=Database.PASSWORD,
                host=Database.HOST_NAME,
                port=3306,
                database=Database.DB_NAME
            )
            return url
        except Exception as e:
            raise ValueError(f"Failed to create DB URL: {e}")
    
    def start_engine(self):
        url = self.create_db_url()
        try:
            engine = create_engine(url=url, echo=True)
            return engine
        except Exception as e:
            raise ValueError(f"Engine creation failed: {e}") 
    
    def create_tables(self, engine):
        engine = engine
        try:
            Base.metadata.create_all(bind=engine)
            print("Tables ensured successfully")
            print("base metadata: ", Base.metadata)
        except Exception as e:
            raise ValueError(f"Table creation failed: {e}")
        