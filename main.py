from fastapi import FastAPI
from api.routes import machine

app = FastAPI(title="Industrial IoT Edge Gateway")

app.include_router(machine.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
