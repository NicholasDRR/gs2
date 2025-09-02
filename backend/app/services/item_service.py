from typing import List, Optional
from app.models.item import Item, ItemCreate, ItemUpdate
from app.models.history import ActionType
from app.repositories.item_repository import ItemRepository
from app.services.history_service import HistoryService


class ItemService:
    """Serviço para lógica de negócio dos itens."""
    
    def __init__(self, item_repository: ItemRepository, history_service: HistoryService = None):
        self.item_repository = item_repository
        self.history_service = history_service
    
    async def create_item(self, item_data: ItemCreate, user_id: str) -> Item:
        """Cria um novo item."""
        # Validar prioridade
        if item_data.priority not in ["low", "medium", "high"]:
            raise ValueError("Prioridade deve ser 'low', 'medium' ou 'high'")
        
        item = await self.item_repository.create_item(item_data, user_id)
        
        # Registrar no histórico
        if self.history_service:
            await self.history_service.create_history(
                action=ActionType.CREATE,
                item_id=item.id,
                item_title=item.title,
                user_id=user_id,
                details=f"Item criado com prioridade {item.priority}"
            )
        
        return item
    
    async def get_all_items(self) -> List[Item]:
        """Busca todos os itens."""
        return await self.item_repository.get_all_items()
    
    async def get_item_by_id(self, item_id: str) -> Optional[Item]:
        """Busca um item por ID."""
        return await self.item_repository.get_item_by_id(item_id)
    
    async def update_item(self, item_id: str, item_data: ItemUpdate, user_id: str) -> Optional[Item]:
        """Atualiza um item."""
        # Verificar se o item existe
        existing_item = await self.item_repository.get_item_by_id(item_id)
        if not existing_item:
            return None
        
        # Validar prioridade se fornecida
        if item_data.priority and item_data.priority not in ["low", "medium", "high"]:
            raise ValueError("Prioridade deve ser 'low', 'medium' ou 'high'")
        
        item = await self.item_repository.update_item(item_id, item_data, user_id)
        
        # Registrar no histórico
        if item and self.history_service:
            changes = []
            if item_data.title and item_data.title != existing_item.title:
                changes.append(f"título alterado de '{existing_item.title}' para '{item_data.title}'")
            if item_data.description is not None and item_data.description != existing_item.description:
                changes.append(f"descrição alterada")
            if item_data.priority and item_data.priority != existing_item.priority:
                changes.append(f"prioridade alterada de '{existing_item.priority}' para '{item_data.priority}'")
            
            details = "Item atualizado: " + ", ".join(changes) if changes else "Item atualizado"
            
            await self.history_service.create_history(
                action=ActionType.UPDATE,
                item_id=item.id,
                item_title=item.title,
                user_id=user_id,
                details=details
            )
        
        return item
    
    async def delete_item(self, item_id: str, user_id: str) -> bool:
        """Deleta um item."""
        # Verificar se o item existe
        existing_item = await self.item_repository.get_item_by_id(item_id)
        if not existing_item:
            return False
        
        success = await self.item_repository.delete_item(item_id)
        
        # Registrar no histórico
        if success and self.history_service:
            await self.history_service.create_history(
                action=ActionType.DELETE,
                item_id=item_id,
                item_title=existing_item.title,
                user_id=user_id,
                details=f"Item '{existing_item.title}' foi removido"
            )
        
        return success
    
    async def toggle_complete(self, item_id: str, completed: bool, user_id: str) -> Optional[Item]:
        """Alterna o status de conclusão de um item."""
        existing_item = await self.item_repository.get_item_by_id(item_id)
        if not existing_item:
            return None
            
        item = await self.item_repository.toggle_complete(item_id, completed, user_id)
        
        # Registrar no histórico
        if item and self.history_service:
            action = ActionType.COMPLETE if completed else ActionType.UNCOMPLETE
            status_text = "concluído" if completed else "marcado como pendente"
            
            await self.history_service.create_history(
                action=action,
                item_id=item.id,
                item_title=item.title,
                user_id=user_id,
                details=f"Item '{item.title}' foi {status_text}"
            )
        
        return item
