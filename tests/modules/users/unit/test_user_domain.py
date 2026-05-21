from datetime import datetime, timezone
from uuid import uuid4

from app.modules.users.domain.user import User


def test_to_dict_returns_correct_structure():
    user_id = uuid4()
    now = datetime.now(timezone.utc)
    user = User(
        id=user_id,
        nombre="Juan",
        apellido="Perez",
        legajo="12345",
        email="juan@example.com",
        created_at=now,
    )

    result = user.to_dict()

    assert result == {
        "id": str(user_id),
        "nombre": "Juan",
        "apellido": "Perez",
        "legajo": "12345",
        "email": "juan@example.com",
        "created_at": now.isoformat(),
    }
