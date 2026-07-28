import jwt
from jwt import PyJWKClient
from fastapi import HTTPException, status

from app.core.config import get_settings

settings = get_settings()
jwks_client = PyJWKClient(settings.keycloak_jwks_url)


def get_current_user_payload(token: str) -> dict:
    try:
        signing_key = jwks_client.get_signing_key_from_jwt(token)

        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=[settings.keycloak_algorithm],
            issuer=settings.keycloak_issuer,
            options={
                "verify_aud": False,
                "verify_iat": False,
            },
        )
        return payload

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired"
        )
    except jwt.InvalidTokenError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Invalid token: {str(e)}"
        )
