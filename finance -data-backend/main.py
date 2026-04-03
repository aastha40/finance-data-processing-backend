from fastapi import FastAPI
import models
from database import engine

from routes.user_routes import router as user_router
from routes.record_routes import router as record_router
from routes.dashboard_routes import router as dashboard_router

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(user_router)
app.include_router(record_router)
app.include_router(dashboard_router)

@app.get("/")
def home():
    return {"message": "Finance Data Processing Backend Running"}