from fastapi import FastAPI

app = FastAPI(
    title="VetAgenda API",
    description="API de agendamento para clínicas veterinárias",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}