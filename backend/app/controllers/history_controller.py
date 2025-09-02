from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query, Request
from app.models.history import History
from app.models.user import User
from app.services.history_service import HistoryService
from app.repositories.history_repository import HistoryRepository
from app.repositories.user_repository import UserRepository
from app.controllers.auth_controller import get_auth_service, get_token_from_request

router = APIRouter(prefix="/history", tags=["history"])


async def get_user_repository() -> UserRepository:
    """Dependency para obter repositório de usuários."""
    from motor.motor_asyncio import AsyncIOMotorClient
    from app.config import settings
    
    client = AsyncIOMotorClient(settings.mongodb_url)
    return UserRepository(client)


async def get_history_repository() -> HistoryRepository:
    """Dependency para obter repositório de histórico."""
    from motor.motor_asyncio import AsyncIOMotorClient
    from app.config import settings
    
    client = AsyncIOMotorClient(settings.mongodb_url)
    return HistoryRepository(client)


async def get_history_service(
    history_repo: HistoryRepository = Depends(get_history_repository),
    user_repo: UserRepository = Depends(get_user_repository)
) -> HistoryService:
    """Dependency para obter serviço de histórico."""
    return HistoryService(history_repo, user_repo)


async def get_current_user(
    request: Request,
    auth_service = Depends(get_auth_service)
) -> User:
    """Dependency para obter usuário atual."""
    token = await get_token_from_request(request)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token não fornecido",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = await auth_service.get_current_user(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user


@router.get("/", response_model=List[History])
async def get_history(
    request: Request,
    limit: int = Query(100, ge=1, le=500, description="Limite de registros a retornar"),
    current_user: User = Depends(get_current_user),
    history_service: HistoryService = Depends(get_history_service)
):
    """Busca o histórico geral das ações."""
    try:
        history = await history_service.get_all_history(limit)
        return history
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.get("/item/{item_id}", response_model=List[History])
async def get_item_history(
    request: Request,
    item_id: str,
    limit: int = Query(50, ge=1, le=200, description="Limite de registros a retornar"),
    current_user: User = Depends(get_current_user),
    history_service: HistoryService = Depends(get_history_service)
):
    """Busca o histórico de um item específico."""
    try:
        history = await history_service.get_history_by_item(item_id, limit)
        return history
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.get("/user/{user_id}", response_model=List[History])
async def get_user_history(
    request: Request,
    user_id: str,
    limit: int = Query(50, ge=1, le=200, description="Limite de registros a retornar"),
    current_user: User = Depends(get_current_user),
    history_service: HistoryService = Depends(get_history_service)
):
    """Busca o histórico de ações de um usuário específico."""
    try:
        history = await history_service.get_history_by_user(user_id, limit)
        return history
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )
