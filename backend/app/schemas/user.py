from pydantic import BaseModel


class UserCreate(BaseModel):
    token: str


class UserRead(BaseModel):
    id: int
    keycloak_id: str
    username: str
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    role: str
