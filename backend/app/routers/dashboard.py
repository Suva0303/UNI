from fastapi import APIRouter
from app.utils.mock_data import get_mock_main_dashboard, get_mock_trends

router = APIRouter(redirect_slashes=False)

@router.get("/main")
async def get_main_dashboard():
    return {
        "total_universities": 125,
        "avg_salary": 95000,
        "employment_rate": 78.5,
        "total_graduates_current_year": 18700,
        "top_employer": "Яндекс"
    }

@router.get("/trends")
async def get_trends():
    return [
        {"year": 2020, "graduates_count": 10500},
        {"year": 2021, "graduates_count": 11200},
        {"year": 2022, "graduates_count": 11800},
        {"year": 2023, "graduates_count": 12500},
        {"year": 2024, "graduates_count": 13100},
    ]

@router.get("/widgets")
async def get_widgets(year: int = 2024, region: str = "", sector: str = ""):
    return {
        "avgSalary": 89000,
        "employmentRate": 82.3,
        "totalGraduates": 14200,
        "topEmployer": "Яндекс"
    }

@router.get("/employment-by-year")
async def get_employment_by_year(year: int = 2024, region: str = "", sector: str = ""):
    return [
        {"year": 2020, "rate": 72.5},
        {"year": 2021, "rate": 75.0},
        {"year": 2022, "rate": 78.2},
        {"year": 2023, "rate": 80.5},
        {"year": 2024, "rate": 82.3}
    ]

@router.get("/industries")
async def get_industries(year: int = 2024, region: str = "", sector: str = ""):
    return [
        {"name": "IT", "percent": 45},
        {"name": "Финансы", "percent": 25},
        {"name": "Образование", "percent": 15},
        {"name": "Медицина", "percent": 10},
        {"name": "Другое", "percent": 5}
    ]

@router.get("/filters")
async def get_filters():
    return {
        "regions": ["Москва", "Санкт-Петербург", "Новосибирск", "Казань", "Екатеринбург"],
        "sectors": ["IT", "Финансы", "Образование", "Медицина", "Торговля"]
    }