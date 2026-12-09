from fastapi import FastAPI

from app.database import Base, engine
from app import models  # noqa: F401  (carrega os modelos para o SQLAlchemy)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="VetAgenda API",
    description="API de agendamento para clínicas veterinárias",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}