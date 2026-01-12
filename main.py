from fastapi import FastAPI

from routers.movies import router as movies_router

app = FastAPI()

@app.get('/')
async def root():
    return {"message": "Hello There!"}

app.include_router(movies_router)