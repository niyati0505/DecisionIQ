from sqlalchemy import create_engine, text
from config import *

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    print("✅ Connected Successfully!")

    db = conn.execute(text("SELECT current_database();"))
    print("Database:", db.scalar())

    schema = conn.execute(text("SELECT current_schema();"))
    print("Schema:", schema.scalar())