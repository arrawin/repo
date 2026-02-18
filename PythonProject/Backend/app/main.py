from fastapi import FastAPI
from Backend.app.database import engine, Base
from Backend.app.routers import router
from Backend.app.logging import logging

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.middleware("http")(logging)

app.include_router(router.router)

@app.get("/")
def root():
    return {"message": "Leave Management API Running"}
