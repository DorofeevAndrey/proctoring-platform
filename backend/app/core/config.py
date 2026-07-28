from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "proctoring-platform"
    app_env: str = "development"

    database_url: str = Field(
        default="postgresql://proctoring:proctoring@localhost:5432/proctoring",
        alias="DATABASE_URL",
    )

    async_database_url: str | None = Field(
        default=None,
        alias="ASYNC_DATABASE_URL",
    )

    keycloak_url: str = Field(
        default="http://localhost:8080",
        alias="KEYCLOAK_URL",
    )

    keycloak_realm: str = Field(
        default="proctoring",
        alias="KEYCLOAK_REALM",
    )

    keycloak_algorithm: str = Field(default="RS256", alias="KEYCLOAK_ALGORITHM")

    keycloak_client_id: str | None = Field(default=None, alias="KEYCLOAK_CLIENT_ID")

    @property
    def keycloak_issuer(self) -> str:
        return f"{self.keycloak_url}/realms/{self.keycloak_realm}"

    @property
    def keycloak_jwks_url(self) -> str:
        return f"{self.keycloak_issuer}" "/protocol/openid-connect/certs"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
