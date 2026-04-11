import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

class ETLConfig:
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "UNI")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
    
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    LOGS_DIR = os.path.join(BASE_DIR, "logs")
    TEST_DATA_DIR = os.path.join(BASE_DIR, "test_data")
    
    os.makedirs(LOGS_DIR, exist_ok=True)
    os.makedirs(TEST_DATA_DIR, exist_ok=True)

config = ETLConfig()
engine = create_engine(config.DATABASE_URL)