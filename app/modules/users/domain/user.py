from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True)
class User:
    id: UUID
    nombre: str
    apellido: str
    legajo: str
    email: str
    created_at: datetime

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "nombre": self.nombre,
            "apellido": self.apellido,
            "legajo": self.legajo,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
