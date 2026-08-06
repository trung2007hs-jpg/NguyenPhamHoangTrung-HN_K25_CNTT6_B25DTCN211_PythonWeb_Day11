from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

URL = 'mysql+pymysql://root:trung2007@localhost:3306/library_db'

engine = create_engine(URL)
Base = declarative_base()

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()