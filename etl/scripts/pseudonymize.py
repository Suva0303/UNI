from sqlalchemy import text
from config import engine

def pseudonymize_students():
    print("[3/5] Псевдонимизация студентов (генерация хэшей)")
    
    with engine.begin() as conn:
        conn.execute(text("""
            ALTER TABLE staging.stg_graduates 
            ADD COLUMN IF NOT EXISTS student_hash VARCHAR(64)
        """))
        
        result = conn.execute(text("""
            UPDATE staging.stg_graduates
            SET student_hash = ENCODE(
                SHA256(CONCAT(university_code, '|', local_student_id, '|', birth_year, '|', gender)::BYTEA),
                'hex'
            )
            WHERE student_hash IS NULL
        """))
        print(f"  - Сгенерировано хэшей: {result.rowcount}")
        
        conn.execute(text("""
            CREATE TEMP TABLE temp_students AS
            SELECT DISTINCT student_hash, birth_year, gender, graduation_year
            FROM staging.stg_graduates
            WHERE student_hash IS NOT NULL
        """))
        
        conn.execute(text("""
            INSERT INTO dwh.dim_student (student_hash, birth_year, gender, graduation_year)
            SELECT student_hash, birth_year, gender, graduation_year
            FROM temp_students
            ON CONFLICT (student_hash) 
            DO UPDATE SET graduation_year = EXCLUDED.graduation_year
        """))
        print("  - Данные обновлены в dwh.dim_student")
        
    return result.rowcount

if __name__ == "__main__":
    pseudonymize_students()