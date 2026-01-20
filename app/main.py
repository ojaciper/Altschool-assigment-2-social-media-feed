from fastapi import FastAPI
from app.api.v1 import auth, user
from app.core.config import settings

app = FastAPI(title="FastApi social media feed")
app.include_router(auth.router, prefix=settings.API_V1_STR, tags=["auth"])
app.include_router(user.router, prefix=settings.API_V1_STR, tags=["user"])


@app.get("/")
def root():
    return {"message":"Welcome to social media feed"}