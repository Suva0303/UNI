def refresh_mart():
    print("[5/5] Обновление витрин mart")
    
    with engine.begin() as conn:
        # Пересоздаём плоскую витрину с company_name
        conn.execute(text("DROP TABLE IF EXISTS mart.employment_fact_flat"))
        conn.execute(text("""
            CREATE TABLE mart.employment_fact_flat AS
            SELECT 
                s.student_hash,
                s.birth_year,
                s.gender,
                s.graduation_year,
                c.company_name,          
                f.salary,
                f.position,
                f.hire_date,
                f.is_employed,
                f.works_by_specialty
            FROM dwh.fact_employment f
            JOIN dwh.dim_student s ON f.student_hash = s.student_hash
            LEFT JOIN dwh.dim_company c ON f.company_id = c.company_id   -- <-- ДОБАВЛЕН JOIN
        """))
        print("  - Создана mart.employment_fact_flat с company_name")
        
        # Агрегаты по годам (без изменений)
        conn.execute(text("DROP TABLE IF EXISTS mart.aggregated_by_year"))
        conn.execute(text("""
            CREATE TABLE mart.aggregated_by_year AS
            SELECT 
                s.graduation_year,
                COUNT(DISTINCT s.student_hash) as total_graduates,
                AVG(f.salary) as avg_salary,
                SUM(CASE WHEN f.is_employed THEN 1 ELSE 0 END) * 100.0 / COUNT(DISTINCT s.student_hash) as employment_rate
            FROM dwh.fact_employment f
            JOIN dwh.dim_student s ON f.student_hash = s.student_hash
            GROUP BY s.graduation_year
            ORDER BY s.graduation_year
        """))
        print("  - Создана mart.aggregated_by_year")