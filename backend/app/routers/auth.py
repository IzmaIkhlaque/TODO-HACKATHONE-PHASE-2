"""Authentication routes for signup, login, and logout."""
from fastapi import APIRouter, Depends, HTTPException, Response
from sqlmodel import Session, select

from app.dependencies.auth import get_current_user
from app.dependencies.database import get_session
from app.models import User
from app.schemas import UserCreate, UserLogin, UserResponse
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/signup", response_model=UserResponse, status_code=201)
def signup(
    user_data: UserCreate,
    session: Session = Depends(get_session),
    response: Response = None,
):
    """
    Register a new user.

    Args:
        user_data: Username and password
        session: Database session
        response: HTTP response to set cookies

    Returns:
        UserResponse with user details (no password)

    Raises:
        HTTPException: 400 if username already exists
    """
    # Check if username already exists
    statement = select(User).where(User.username == user_data.username)
    existing_user = session.exec(statement).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Username already taken")

    # Hash password and create user
    hashed_password = auth_service.hash_password(user_data.password)
    new_user = User(username=user_data.username, hashed_password=hashed_password)

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    # Generate JWT token
    token = auth_service.create_access_token(new_user.id)

    # Set token in httpOnly cookie (cross-origin compatible)
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=True,  # Required for SameSite=None
        samesite="none",  # Allow cross-origin cookies
        max_age=24 * 60 * 60,  # 24 hours
    )

    return new_user


@router.post("/login", response_model=UserResponse)
def login(
    login_data: UserLogin,
    session: Session = Depends(get_session),
    response: Response = None,
):
    """
    Authenticate user and return JWT token.

    Args:
        login_data: Username and password
        session: Database session
        response: HTTP response to set cookies

    Returns:
        UserResponse with user details

    Raises:
        HTTPException: 401 if credentials are invalid
    """
    # Find user by username
    statement = select(User).where(User.username == login_data.username)
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Verify password
    if not auth_service.verify_password(login_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Generate JWT token
    token = auth_service.create_access_token(user.id)

    # Set token in httpOnly cookie (cross-origin compatible)
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=True,  # Required for SameSite=None
        samesite="none",  # Allow cross-origin cookies
        max_age=24 * 60 * 60,
    )

    return user


@router.post("/logout", status_code=204)
def logout(response: Response = None):
    """
    Logout user by clearing the access token cookie.

    Args:
        response: HTTP response to clear cookies
    """
    response.set_cookie(
        key="access_token",
        value="",
        httponly=True,
        secure=True,
        samesite="none",
        max_age=0,
    )
    return None


@router.get("/me", response_model=UserResponse)
def get_current_user_info(
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Get current authenticated user information.

    This endpoint is for testing JWT middleware.

    Args:
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        UserResponse with current user details
    """
    user = session.get(User, current_user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user
