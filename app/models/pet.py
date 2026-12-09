from datetime import date
from sqlalchemy import String, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Pet(Base):
    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100))
    especie: Mapped[str] = mapped_column(String(20))  # cachorro, gato ou outro
    raca: Mapped[str | None] = mapped_column(String(50))
    data_nascimento: Mapped[date | None] = mapped_column(Date)
    tutor_id: Mapped[int] = mapped_column(ForeignKey("tutores.id"))

    tutor: Mapped["Tutor"] = relationship(back_populates="pets")
    consultas: Mapped[list["Consulta"]] = relationship(back_populates="pet")