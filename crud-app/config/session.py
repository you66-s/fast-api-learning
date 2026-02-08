from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
from .database import Database

class SessionLocal:  
    def __init__(self):
        database = Database()
        engine = database.start_engine ()
        database.create_tables(engine=engine)
        self.session = sessionmaker(
            bind=engine,
            autoflush=False,
        )

    @contextmanager
    def start_session(self):
        db = self.session()
        try:
            yield db
        finally:
            db.close()


# Explication:
# Session c'est un intermédiaire entre le code python et la base des données
# Flush traduit tous les changements Python en commandes SQL
# Commit rend les changements valident et permanents.

# Session_maker, prépare et configure l'espace de travail