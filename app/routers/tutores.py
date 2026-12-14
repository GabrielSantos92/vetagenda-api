from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Pet, Tutor
from app.schemas.pet import PetCreate, PetResponse
from app.schemas.tutor import TutorCreate, TutorResponse, TutorUpdate

router = APIRouter(prefix="/tutores", tags=["Tutores"])


def buscar_tutor_ou_404(tutor_id: int, db: Session) -> Tutor:
    tutor = db.get(Tutor, tutor_id)
    if not tutor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tutor não encontrado",
        )
    return tutor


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


@router.get("/{tutor_id}", response_model=TutorResponse)
def detalhar_tutor(tutor_id: int, db: Session = Depends(get_db)):
    return buscar_tutor_ou_404(tutor_id, db)


@router.put("/{tutor_id}", response_model=TutorResponse)
def atualizar_tutor(tutor_id: int, dados: TutorUpdate, db: Session = Depends(get_db)):
    tutor = buscar_tutor_ou_404(tutor_id, db)

    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(tutor, campo, valor)

    db.commit()
    db.refresh(tutor)
    return tutor


@router.delete("/{tutor_id}", status_code=status.HTTP_204_NO_CONTENT)
def remover_tutor(tutor_id: int, db: Session = Depends(get_db)):
    tutor = buscar_tutor_ou_404(tutor_id, db)

    if tutor.pets:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível remover um tutor que possui pets cadastrados",
        )

    db.delete(tutor)
    db.commit()


@router.post(
    "/{tutor_id}/pets",
    response_model=PetResponse,
    status_code=status.HTTP_201_CREATED,
)
def cadastrar_pet(tutor_id: int, dados: PetCreate, db: Session = Depends(get_db)):
    buscar_tutor_ou_404(tutor_id, db)

    pet = Pet(**dados.model_dump(), tutor_id=tutor_id)
    db.add(pet)
    db.commit()
    db.refresh(pet)
    return pet


@router.get("/{tutor_id}/pets", response_model=list[PetResponse])
def listar_pets_do_tutor(tutor_id: int, db: Session = Depends(get_db)):
    tutor = buscar_tutor_ou_404(tutor_id, db)
    return tutor.pets