from fastapi import APIRouter, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user_payload
from app.core.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserRead
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    token = credentials.credentials
    return get_current_user_payload(token)


def get_user_service(session: AsyncSession = Depends(get_db)) -> UserService:
    repository = UserRepository(session)
    return UserService(repository)


@router.post("", response_model=UserRead)
async def create_user(
    payload: dict = Depends(get_current_user),
    service: UserService = Depends(get_user_service),
):
    user = await service.create_user(payload)
    return UserRead.model_validate(
        {
            "id": user.id,
            "keycloak_id": user.keycloak_id,
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "role": user.role,
        }
    )
