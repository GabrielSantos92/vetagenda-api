from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator


def _validar_cpf(cpf: str) -> str:
    numeros = "".join(c for c in cpf if c.isdigit())
    if len(numeros) != 11:
        raise ValueError("CPF deve ter 11 dígitos")
    return numeros


class TutorBase(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    cpf: str
    telefone: str = Field(min_length=8, max_length=20)
    email: str | None = None

    @field_validator("cpf")
    @classmethod
    def validar_cpf(cls, valor: str) -> str:
        return _validar_cpf(valor)


class TutorCreate(TutorBase):
    pass


class TutorUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=2, max_length=100)
    telefone: str | None = Field(default=None, min_length=8, max_length=20)
    email: str | None = None


class TutorResponse(TutorBase):
    id: int
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)