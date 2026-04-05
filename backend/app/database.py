import asyncpg
from .config import settings

async def get_db_connection():
    conn = await asyncpg.connect(
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        database=settings.DB_NAME,   # здесь будет UNI
        user=settings.DB_USER,
        password=settings.DB_PASSWORD
    )
    return conn