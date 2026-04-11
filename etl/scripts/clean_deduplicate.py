from sqlalchemy import text
from config import engine

def clean_and_deduplicate():
    print("[2/5] Очистка и дедупликация данных в staging")
    
    with engine.begin() as conn:
        result = conn.execute(text("""
            DELETE FROM staging.stg_graduates 
            WHERE university_code IS NULL OR local_student_id IS NULL OR graduation_year IS NULL
        """))
        print(f"  - Удалено строк с пустыми полями: {result.rowcount}")
        
        conn.execute(text("""
            CREATE TEMP TABLE temp_unique AS
            SELECT DISTINCT ON (university_code, local_student_id) *
            FROM staging.stg_graduates
            ORDER BY university_code, local_student_id, load_timestamp DESC
        """))
        
        conn.execute(text("TRUNCATE staging.stg_graduates"))
        
        result = conn.execute(text("INSERT INTO staging.stg_graduates SELECT * FROM temp_unique"))
        print(f"  - Оставлено уникальных строк: {result.rowcount}")
        
        conn.execute(text("""
            ALTER TABLE staging.stg_graduates 
            ALTER COLUMN birth_year TYPE INT USING birth_year::INT,
            ALTER COLUMN graduation_year TYPE INT USING graduation_year::INT,
            ALTER COLUMN salary TYPE NUMERIC(10,2) USING salary::NUMERIC,
            ALTER COLUMN hire_date TYPE DATE USING hire_date::DATE
        """))
        
    return result.rowcount

if __name__ == "__main__":
    clean_and_deduplicate()