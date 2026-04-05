from fastapi import APIRouter
from app.utils.mock_data import get_mock_articles, get_mock_article_by_id

router = APIRouter(redirect_slashes=False)

@router.get("/")
async def get_articles():
    return get_mock_articles()

@router.get("/fresh")
async def get_fresh_articles(limit: int = 3):
    articles = get_mock_articles()
    return articles[:limit]

@router.get("/{article_id}")
async def get_article(article_id: int):
    return get_mock_article_by_id(article_id)