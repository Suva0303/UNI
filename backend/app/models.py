from pydantic import BaseModel
from typing import Optional

class University(BaseModel):
    id: int
    name: str
    city: str
    rating: Optional[float] = None
    avg_salary: Optional[float] = None
    employment_rate: Optional[float] = None

class MainDashboard(BaseModel):
    total_universities: int
    avg_salary: float
    employment_rate: float
    total_graduates_current_year: int
    top_employer: Optional[str] = None

class TrendPoint(BaseModel):
    year: int
    graduates_count: int