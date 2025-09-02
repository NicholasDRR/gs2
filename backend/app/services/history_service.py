from typing import List
from app.models.history import History, HistoryCreate, ActionType
from app.repositories.history_repository import HistoryRepository
from app.repositories.user_repository import UserRepository


class HistoryService:
    """Serviço para lógica de negócio do histórico."""
    
    def __init__(self, history_repository: HistoryRepository, user_repository: UserRepository):
        self.history_repository = history_repository
        self.user_repository = user_repository
    
    async def create_history(
        self, 
        action: ActionType, 
        item_id: str, 
        item_title: str, 
        user_id: str, 
        details: str
    ) -> History:
        """Cria um novo registro de histórico."""
        # Buscar o nome do usuário
        user = await self.user_repository.get_user_by_id(user_id)
        username = user.username if user else "Usuário desconhecido"
        
        history_data = HistoryCreate(
            action=action,
            item_id=item_id,
            user_id=user_id,
            details=details,
            item_title=item_title,
            username=username
        )
        
        return await self.history_repository.create_history(history_data)
    
    async def get_all_history(self, limit: int = 100) -> List[History]:
        """Busca todo o histórico."""
        return await self.history_repository.get_all_history(limit)
    
    async def get_history_by_item(self, item_id: str, limit: int = 50) -> List[History]:
        """Busca histórico de um item específico."""
        return await self.history_repository.get_history_by_item(item_id, limit)
    
    async def get_history_by_user(self, user_id: str, limit: int = 50) -> List[History]:
        """Busca histórico de um usuário específico."""
        return await self.history_repository.get_history_by_user(user_id, limit)
