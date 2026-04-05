from typing import List, Dict

def get_mock_universities() -> List[Dict]:
    return [
        {"id": 1, "name": "МГУ им. Ломоносова", "city": "Москва", "rating": 98.5, "avg_salary": 120000, "employment_rate": 92.0},
        {"id": 2, "name": "СПбГУ", "city": "Санкт-Петербург", "rating": 96.2, "avg_salary": 105000, "employment_rate": 88.0},
        {"id": 3, "name": "НГУ", "city": "Новосибирск", "rating": 92.0, "avg_salary": 98000, "employment_rate": 84.0},
        {"id": 4, "name": "ВШЭ", "city": "Москва", "rating": 94.7, "avg_salary": 115000, "employment_rate": 90.0},
    ]

def get_mock_main_dashboard() -> dict:
    return {
        "total_universities": 4,
        "avg_salary": 95000,
        "employment_rate": 85.5,
        "total_graduates_current_year": 12800,
        "top_employer": "Яндекс"
    }

def get_mock_trends() -> List[dict]:
    return [
        {"year": 2020, "graduates_count": 10500},
        {"year": 2021, "graduates_count": 11200},
        {"year": 2022, "graduates_count": 11800},
        {"year": 2023, "graduates_count": 12500},
        {"year": 2024, "graduates_count": 13100},
    ]

def get_mock_widgets():
    return {
        "avgSalary": 89000,
        "employmentRate": 82.3,
        "totalGraduates": 14200,
        "topEmployer": "Яндекс"
    }

def get_mock_employment_by_year():
    return [
        {"year": 2020, "rate": 72.5},
        {"year": 2021, "rate": 75.0},
        {"year": 2022, "rate": 78.2},
        {"year": 2023, "rate": 80.5},
        {"year": 2024, "rate": 82.3}
    ]

def get_mock_industries():
    return [
        {"name": "IT", "percent": 45},
        {"name": "Финансы", "percent": 25},
        {"name": "Образование", "percent": 15},
        {"name": "Медицина", "percent": 10},
        {"name": "Другое", "percent": 5}
    ]

def get_mock_filters():
    return {
        "regions": ["Москва", "Санкт-Петербург", "Новосибирск", "Казань", "Екатеринбург"],
        "sectors": ["IT", "Финансы", "Образование", "Медицина", "Торговля"]
    }

def get_mock_top_universities():
    return [
        {"name": "МГУ", "employed_count": 3200},
        {"name": "СПбГУ", "employed_count": 2800},
        {"name": "ВШЭ", "employed_count": 2500},
        {"name": "НГУ", "employed_count": 2100},
    ]

def get_mock_regional_employment():
    return [
        {"region": "Москва", "employed_count": 4500},
        {"region": "Санкт-Петербург", "employed_count": 3100},
        {"region": "Новосибирск", "employed_count": 1800},
        {"region": "Казань", "employed_count": 1500},
    ]

def get_mock_cities():
    return ["Москва", "Санкт-Петербург", "Новосибирск", "Казань", "Екатеринбург"]

def get_mock_articles():
    return [
        {
            "id": 1,
            "title": "Рынок труда для выпускников IT в 2025",
            "summary": "Аналитика спроса на разработчиков и аналитиков",
            "content": "<p>Полная статья...</p>",
            "published_at": "2025-03-15T10:00:00Z",
            "category": "Аналитика",
            "image_url": ""
        },
        {
            "id": 2,
            "title": "Топ-10 вузов по зарплатам выпускников",
            "summary": "Исследование доходов молодых специалистов",
            "content": "<p>Детали рейтинга...</p>",
            "published_at": "2025-03-10T12:00:00Z",
            "category": "Рейтинги",
            "image_url": ""
        }
    ]

def get_mock_article_by_id(article_id: int):
    for a in get_mock_articles():
        if a["id"] == article_id:
            return a
    return {"error": "Article not found"}