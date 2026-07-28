from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    async def create_user(self, payload: dict) -> User:
        keycloak_id = payload.get("sub")
        if not keycloak_id:
            raise ValueError("Token payload does not contain a user identifier")

        username = (
            payload.get("preferred_username")
            or payload.get("name")
            or payload.get("username")
            or "unknown"
        )
        email = payload.get("email")
        first_name = payload.get("given_name")
        last_name = payload.get("family_name")
        if not (first_name or last_name):
            name = payload.get("name")
            if isinstance(name, str):
                parts = name.strip().split()
                if parts:
                    first_name = first_name or parts[0]
                    last_name = last_name or (parts[-1] if len(parts) > 1 else None)

        roles = self._extract_roles(payload)
        role = next(
            (
                item
                for item in roles
                if item not in {"offline_access", "uma_authorization"}
            ),
            "employee",
        )

        user = User(
            keycloak_id=keycloak_id,
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            role=role,
        )
        return await self.repository.create_or_update(user)

    @staticmethod
    def _extract_roles(payload: dict) -> list[str]:
        roles: list[str] = []

        realm_access = payload.get("realm_access")
        if isinstance(realm_access, dict):
            realm_roles = realm_access.get("roles", [])
            if isinstance(realm_roles, list):
                roles.extend(realm_roles)

        resource_access = payload.get("resource_access")
        if isinstance(resource_access, dict):
            for access in resource_access.values():
                if isinstance(access, dict):
                    access_roles = access.get("roles", [])
                    if isinstance(access_roles, list):
                        roles.extend(access_roles)

        token_roles = payload.get("roles")
        if isinstance(token_roles, list):
            roles.extend(token_roles)

        result: list[str] = []
        for role in roles:
            if role and role not in result:
                result.append(role)
        return result

    async def list_users(self) -> list[User]:
        return await self.repository.list_all()
