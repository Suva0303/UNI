from sqlalchemy import text
from config import engine

def load_dwh():
    print("[4/5] Перенос данных из staging в dwh")
    
    with engine.begin() as conn:
        conn.execute(text("""
            INSERT INTO dwh.dim_company (company_name)
            SELECT DISTINCT company_name
            FROM staging.stg_graduates s
            WHERE company_name IS NOT NULL
            AND NOT EXISTS (SELECT 1 FROM dwh.dim_company c WHERE c.company_name = s.company_name)
        """))
        
        result = conn.execute(text("""
            INSERT INTO dwh.fact_employment (student_hash, company_id, salary, position, hire_date, is_employed, works_by_specialty)
            SELECT s.student_hash, c.company_id, s.salary, s.position, s.hire_date, s.is_employed, s.works_by_specialty
            FROM staging.stg_graduates s
            LEFT JOIN dwh.dim_company c ON c.company_name = s.company_name
            WHERE s.student_hash IS NOT NULL
            ON CONFLICT (employment_id) DO NOTHING
        """))
        print(f"  - Добавлено фактов трудоустройства: {result.rowcount}")
        
    return result.rowcount

if __name__ == "__main__":
    load_dwh()