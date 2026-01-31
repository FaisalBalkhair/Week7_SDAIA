import os
import sys
from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
load_dotenv()

# Read DB URL from environment (use service name 'db' in Docker)
DATABASE_URL = os.getenv("DATABASE_URL")

# Create synchronous engine compatible with SQLModel
engine = create_engine(DATABASE_URL, echo=False, future=True)

def get_session():
    """Yield a SQLModel Session (use as FastAPI dependency)."""
    with Session(engine) as session:
        yield session

def init_db():
    """Create database tables from SQLModel metadata."""
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    # simple smoke test
    try:
        with engine.connect() as conn:
            conn.exec_driver_sql("SELECT 1")
        print("DB OK")
        sys.exit(0)
    except Exception as exc:
        print("DB connection failed:", exc)
        sys.exit(1)
