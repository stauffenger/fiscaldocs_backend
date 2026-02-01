from fastapi import APIRouter, HTTPException
from sqlalchemy.exc import IntegrityError

from app.db.utils import get_session
from app.models.client import Client as DBClient
from app.api.schemas.client import Client, ClientResponse
from app.core.security.bcrypt_tools import hash_password

router = APIRouter()

@router.post("/client/register", response_model=ClientResponse)
def register(body: Client):
    with get_session() as session:
        new_user = DBClient(
            first_name=body.first_name,
            last_name=body.last_name,
            email=body.email,
            password=hash_password(body.password),
            phone=body.phone,
            gender=body.gender,
            date_of_birth=body.date_of_birth,
            city=body.location.city if body.location else None,
            district=body.location.district if body.location else None,
            state=body.location.state if body.location else None,
            marketing_opt_in=body.marketing_opt_in,
            scopes=" ".join(sorted(set(body.scopes))),
        )

        session.add(new_user)
        try:
            session.commit()
        except IntegrityError:
            raise HTTPException(409, "Email already registered")
        session.refresh(new_user)
        return new_user
