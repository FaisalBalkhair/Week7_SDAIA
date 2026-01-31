print("🚀 Script started")
import sys
from sqlalchemy import text
from db import engine

try:
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    print("✅ Database connection successful")
    sys.exit(0)
except Exception as e:
    print("❌ Database connection failed")
    print(e)
    sys.exit(1)