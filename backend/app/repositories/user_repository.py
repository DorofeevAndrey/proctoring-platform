from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_keycloak_id(self, keycloak_id: str) -> User | None:
        result = await self.session.execute(
            select(User).where(User.keycloak_id == keycloak_id)
        )
        return result.scalar_one_or_none()

    async def create(self, user: User) -> User:
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def create_or_update(self, user: User) -> User:
        existing_user = await self.get_by_keycloak_id(user.keycloak_id)
        if existing_user is not None:
            existing_user.username = user.username
            existing_user.email = user.email
            existing_user.first_name = user.first_name
            existing_user.last_name = user.last_name
            existing_user.role = user.role
            await self.session.commit()
            await self.session.refresh(existing_user)
            return existing_user

        return await self.create(user)

    async def list_all(self) -> list[User]:
        result = await self.session.execute(select(User))
        return list(result.scalars().all())
