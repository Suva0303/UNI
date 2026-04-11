from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import universities, dashboard, articles

app = FastAPI(title="CareerTrace API", version="1.0")

# Разрешаем запросы с фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # адрес вашего фронта
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(universities.router, prefix="/universities", tags=["universities"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
app.include_router(articles.router, prefix="/articles", tags=["articles"])

@app.get("/")
async def root():
    return {"message": "CareerTrace API is running"}