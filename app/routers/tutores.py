from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Tutor
from app.schemas.tutor import TutorCreate, TutorResponse

router = APIRouter(prefix="/tutores", tags=["Tutores"])


@router.post("", response_model=TutorResponse, status_code=status.HTTP_201_CREATED)
def criar_tutor(dados: TutorCreate, db: Session = Depends(get_db)):
    existente = db.scalar(select(Tutor).where(Tutor.cpf == dados.cpf))
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Já existe um tutor cadastrado com este CPF",
        )

    tutor = Tutor(**dados.model_dump())
    db.add(tutor)
    db.commit()
    db.refresh(tutor)
    return tutor


@router.get("", response_model=list[TutorResponse])
def listar_tutores(nome: str | None = None, db: Session = Depends(get_db)):
    consulta = select(Tutor).order_by(Tutor.nome)
    if nome:
        consulta = consulta.where(Tutor.nome.ilike(f"%{nome}%"))
    return db.scalars(consulta).all()