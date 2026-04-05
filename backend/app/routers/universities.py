from fastapi import APIRouter
from app.utils.mock_data import (
    get_mock_universities,
    get_mock_top_universities,
    get_mock_regional_employment,
    get_mock_cities
)
from app.models import University

router = APIRouter(redirect_slashes=False)

@router.get("/", response_model=list[University])
async def get_universities():
    return get_mock_universities()

@router.get("/top")
async def get_top_universities():
    return get_mock_top_universities()

@router.get("/regional-employment")
async def get_regional_employment():
    return get_mock_regional_employment()

@router.get("/cities")
async def get_cities():
    return get_mock_cities()