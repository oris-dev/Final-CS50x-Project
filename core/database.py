from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from core.models import Base

# Get the directory where database.py is located
BASE_DIR = Path(__file__).resolve().parent
db_path = BASE_DIR / "fitness_app.db"

# SQLite connection string
SQLALCHEMY_DATABASE_URL = f"sqlite:///{db_path}"

# allowing more than one thread to communicate with the database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# making sure each request a unique session, actively locking multiple changes to the database in the same milisecond
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    Base.metadata.create_all(bind=engine)


init_db()
