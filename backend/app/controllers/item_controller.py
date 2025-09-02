from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.models.item import Item, ItemCreate, ItemUpdate
from app.models.user import User
from app.services.item_service import ItemService
from app.services.history_service import HistoryService
from app.repositories.item_repository import ItemRepository
from app.repositories.history_repository import HistoryRepository
from app.repositories.user_repository import UserRepository
from app.controllers.auth_controller import get_auth_service, get_token_from_request

router = APIRouter(prefix="/items", tags=["items"])
security = HTTPBearer()


async def get_item_repository() -> ItemRepository:
    """Dependency para obter repositório de itens."""
    from motor.motor_asyncio import AsyncIOMotorClient
    from app.config import settings
    
    client = AsyncIOMotorClient(settings.mongodb_url)
    return ItemRepository(client)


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


async def get_item_service(
    item_repo: ItemRepository = Depends(get_item_repository),
    history_service: HistoryService = Depends(get_history_service)
) -> ItemService:
    """Dependency para obter serviço de itens."""
    return ItemService(item_repo, history_service)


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


@router.post("/", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(
    item_data: ItemCreate,
    current_user: User = Depends(get_current_user),
    item_service: ItemService = Depends(get_item_service)
):
    """Cria um novo item na lista."""
    try:
        item = await item_service.create_item(item_data, current_user.id)
        return item
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.get("/", response_model=List[Item])
async def get_items(
    current_user: User = Depends(get_current_user),
    item_service: ItemService = Depends(get_item_service)
):
    """Busca todos os itens da lista."""
    try:
        items = await item_service.get_all_items()
        return items
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.get("/{item_id}", response_model=Item)
async def get_item(
    item_id: str,
    current_user: User = Depends(get_current_user),
    item_service: ItemService = Depends(get_item_service)
):
    """Busca um item específico por ID."""
    item = await item_service.get_item_by_id(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item não encontrado"
        )
    return item


@router.put("/{item_id}", response_model=Item)
async def update_item(
    item_id: str,
    item_data: ItemUpdate,
    current_user: User = Depends(get_current_user),
    item_service: ItemService = Depends(get_item_service)
):
    """Atualiza um item da lista."""
    try:
        item = await item_service.update_item(item_id, item_data, current_user.id)
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item não encontrado"
            )
        return item
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(
    item_id: str,
    current_user: User = Depends(get_current_user),
    item_service: ItemService = Depends(get_item_service)
):
    """Deleta um item da lista."""
    success = await item_service.delete_item(item_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item não encontrado"
        )


@router.patch("/{item_id}/complete", response_model=Item)
async def toggle_complete(
    item_id: str,
    data: dict,
    current_user: User = Depends(get_current_user),
    item_service: ItemService = Depends(get_item_service)
):
    """Alterna o status de conclusão de um item."""
    completed = data.get("completed", False)
    
    item = await item_service.toggle_complete(item_id, completed, current_user.id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item não encontrado"
        )
    return item
