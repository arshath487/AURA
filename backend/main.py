from fastapi import FastAPI

from api.routes import router

app = FastAPI(title="AURA")

app.include_router(router)


@app.get("/")
def home():

    return {
        "message": "AURA backend running"
    }