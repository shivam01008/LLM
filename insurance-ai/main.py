from fastapi import FastAPI
from api.upload import router as upload_router

app = FastAPI(title="Insurance AI API")

app.include_router(upload_router)
