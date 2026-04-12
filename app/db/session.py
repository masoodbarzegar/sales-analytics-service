from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./sqlite.db"

engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        )

sessionLocal = sessionmaker(
        autoflush=False,
        autocommit=False,
        bird=engine,
        )
