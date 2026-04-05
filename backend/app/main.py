from fastapi import FastAPI
from app.routers import universities, dashboard, articles

app = FastAPI(title="CareerTrace API", version="1.0")

app.include_router(universities.router, prefix="/universities", tags=["universities"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
app.include_router(articles.router, prefix="/articles", tags=["articles"])

@app.get("/")
async def root():
    return {"message": "CareerTrace API is running"}