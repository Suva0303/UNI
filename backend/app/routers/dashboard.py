from fastapi import APIRouter, Query
from app.database import get_db_connection

router = APIRouter(redirect_slashes=False)

@router.get("/main")
async def get_main_dashboard():
    conn = await get_db_connection()
    try:
        total_universities = await conn.fetchval("SELECT COUNT(*) FROM dwh.dim_university")
        avg_salary = await conn.fetchval("SELECT AVG(avg_salary) FROM mart.aggregated_by_year")
        employment_rate = await conn.fetchval("SELECT AVG(employment_rate) FROM mart.aggregated_by_year")
        total_graduates_current_year = await conn.fetchval(
            "SELECT total_graduates FROM mart.aggregated_by_year WHERE graduation_year = 2024"
        ) or 0
        top_employer = await conn.fetchval("""
            SELECT company_name
            FROM mart.employment_fact_flat
            WHERE company_name IS NOT NULL
            GROUP BY company_name
            ORDER BY AVG(salary) DESC
            LIMIT 1
        """) or "—"
        
        return {
            "total_universities": total_universities or 0,
            "avg_salary": float(avg_salary or 0),
            "employment_rate": float(employment_rate or 0),
            "total_graduates_current_year": total_graduates_current_year,
            "top_employer": top_employer
        }
    finally:
        await conn.close()

@router.get("/widgets")
async def get_widgets(
    year: int = Query(2024, description="Год выпуска"),
    region: str = Query("", description="Регион (пока не используется)"),
    sector: str = Query("", description="Сектор (пока не используется)")
):
    conn = await get_db_connection()
    try:
        row = await conn.fetchrow("""
            SELECT avg_salary, employment_rate, total_graduates
            FROM mart.aggregated_by_year
            WHERE graduation_year = $1
        """, year)
        
        avg_salary = float(row['avg_salary']) if row else 0
        employment_rate = float(row['employment_rate']) if row else 0
        total_graduates = row['total_graduates'] if row else 0
        
        top_employer = await conn.fetchval("""
            SELECT company_name
            FROM mart.employment_fact_flat
            WHERE graduation_year = $1 AND company_name IS NOT NULL
            GROUP BY company_name
            ORDER BY AVG(salary) DESC
            LIMIT 1
        """, year) or "—"
        
        return {
            "avgSalary": avg_salary,
            "employmentRate": employment_rate,
            "totalGraduates": total_graduates,
            "topEmployer": top_employer
        }
    finally:
        await conn.close()

@router.get("/trends")
async def get_trends(
    year: int = Query(2024, description="Год (не используется, возвращаем все годы)"),
    region: str = Query(""),
    sector: str = Query("")
):
    conn = await get_db_connection()
    try:
        rows = await conn.fetch("""
            SELECT graduation_year as year, total_graduates as graduates_count
            FROM mart.aggregated_by_year
            ORDER BY graduation_year
        """)
        return [{"year": r["year"], "graduates_count": r["graduates_count"]} for r in rows]
    finally:
        await conn.close()

@router.get("/employment-by-year")
async def get_employment_by_year(
    year: int = Query(2024, description="Год (не используется, возвращаем все годы)"),
    region: str = Query(""),
    sector: str = Query("")
):
    conn = await get_db_connection()
    try:
        rows = await conn.fetch("""
            SELECT graduation_year as year, employment_rate as rate
            FROM mart.aggregated_by_year
            ORDER BY graduation_year
        """)
        return [{"year": r["year"], "rate": r["rate"]} for r in rows]
    finally:
        await conn.close()

@router.get("/industries")
async def get_industries(
    year: int = Query(2024, description="Год выпуска"),
    region: str = Query(""),
    sector: str = Query("")
):
    # Пока возвращаем мок-данные (если хотите реальные – раскомментируйте блок ниже)
    # conn = await get_db_connection()
    # try:
    #     rows = await conn.fetch("""
    #         SELECT industry_name as name, COUNT(*) as cnt
    #         FROM mart.employment_fact_flat
    #         WHERE graduation_year = $1 AND industry_name IS NOT NULL
    #         GROUP BY industry_name
    #     """, year)
    #     total = sum(r["cnt"] for r in rows)
    #     return [{"name": r["name"], "percent": round(r["cnt"] / total * 100)} for r in rows]
    # finally:
    #     await conn.close()
    
    # Мок для демонстрации
    return [
        {"name": "IT", "percent": 45},
        {"name": "Финансы", "percent": 25},
        {"name": "Образование", "percent": 15},
        {"name": "Медицина", "percent": 10},
        {"name": "Другое", "percent": 5}
    ]

@router.get("/filters")
async def get_filters():
    conn = await get_db_connection()
    try:
        regions = await conn.fetch("SELECT region_name FROM dwh.dim_region ORDER BY region_name")
        region_list = [r["region_name"] for r in regions] if regions else ["Москва", "Санкт-Петербург", "Новосибирск", "Казань", "Екатеринбург"]
        
        sectors = await conn.fetch("SELECT industry_name FROM dwh.dim_industry ORDER BY industry_name")
        sector_list = [s["industry_name"] for s in sectors] if sectors else ["IT", "Финансы", "Образование", "Медицина", "Торговля"]
        
        return {"regions": region_list, "sectors": sector_list}
    finally:
        await conn.close()