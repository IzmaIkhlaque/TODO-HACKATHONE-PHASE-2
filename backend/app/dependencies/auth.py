"""Authentication dependencies for JWT verification."""
import os
from typing import Optional

from dotenv import load_dotenv
from fastapi import Cookie, Header, HTTPException
from jose import JWTError, jwt

load_dotenv()

BETTER_AUTH_SECRET = os.getenv("BETTER_AUTH_SECRET")
ALGORITHM = "HS256"


async def get_current_user(
    authorization: Optional[str] = Header(None),
    access_token: Optional[str] = Cookie(None),
) -> int:
    """
    Dependency to get current authenticated user ID from JWT token.

    Args:
        authorization: Authorization header (Bearer token)
        access_token: Access token from cookie

    Returns:
        User ID extracted from JWT token

    Raises:
        HTTPException: 401 if token is missing or invalid
    """
    # Extract token from Authorization header or cookie
    token = None
    if authorization:
        if authorization.startswith("Bearer "):
            token = authorization.split("Bearer ")[1]
        else:
            token = authorization
    elif access_token:
        token = access_token

    if not token:
        raise HTTPException(status_code=401, detail="Authentication required")

    try:
        # Decode and verify JWT token
        payload = jwt.decode(token, BETTER_AUTH_SECRET, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return user_id

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
