from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

Especie = Literal["cachorro", "gato", "outro"]


class PetBase(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    especie: Especie
    raca: str | None = Field(default=None, max_length=50)
    data_nascimento: date | None = None

    @field_validator("data_nascimento")
    @classmethod
    def validar_data_nascimento(cls, valor: date | None) -> date | None:
        if valor and valor > date.today():
            raise ValueError("Data de nascimento não pode estar no futuro")
        return valor


class PetCreate(PetBase):
    pass


class PetResponse(PetBase):
    id: int
    tutor_id: int

    model_config = ConfigDict(from_attributes=True)