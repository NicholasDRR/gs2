from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from bson import ObjectId
from app.models.item import Item, ItemCreate, ItemUpdate, ItemInDB
from app.config import settings


class ItemRepository:
    """Repositório para operações de itens no MongoDB."""
    
    def __init__(self, client: AsyncIOMotorClient):
        self.client = client
        self.database = self.client[settings.database_name]
        self.collection = self.database.items
    
    async def create_item(self, item_data: ItemCreate, user_id: str) -> Item:
        """Cria um novo item."""
        item_dict = item_data.dict()
        item_dict.update({
            "created_by": user_id,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "completed": False
        })
        
        result = await self.collection.insert_one(item_dict)
        item_dict["_id"] = str(result.inserted_id)
        
        return Item(**{**item_dict, "id": item_dict["_id"]})
    
    async def get_all_items(self) -> List[Item]:
        """Busca todos os itens."""
        cursor = self.collection.find({})
        items = []
        
        async for item_doc in cursor:
            item_doc["id"] = str(item_doc["_id"])
            items.append(Item(**item_doc))
        
        return items
    
    async def get_item_by_id(self, item_id: str) -> Optional[Item]:
        """Busca um item por ID."""
        try:
            item_doc = await self.collection.find_one({"_id": ObjectId(item_id)})
            if item_doc:
                item_doc["id"] = str(item_doc["_id"])
                return Item(**item_doc)
        except Exception:
            pass
        return None
    
    async def update_item(self, item_id: str, item_data: ItemUpdate, user_id: str) -> Optional[Item]:
        """Atualiza um item."""
        try:
            update_dict = {k: v for k, v in item_data.dict().items() if v is not None}
            update_dict.update({
                "updated_at": datetime.utcnow(),
                "updated_by": user_id
            })
            
            # Se completando o item, adicionar data de conclusão
            if update_dict.get("completed") == True:
                update_dict["completed_at"] = datetime.utcnow()
            elif update_dict.get("completed") == False:
                update_dict["completed_at"] = None
            
            result = await self.collection.update_one(
                {"_id": ObjectId(item_id)},
                {"$set": update_dict}
            )
            
            if result.modified_count > 0:
                return await self.get_item_by_id(item_id)
        except Exception:
            pass
        return None
    
    async def delete_item(self, item_id: str) -> bool:
        """Deleta um item."""
        try:
            result = await self.collection.delete_one({"_id": ObjectId(item_id)})
            return result.deleted_count > 0
        except Exception:
            return False
    
    async def toggle_complete(self, item_id: str, completed: bool, user_id: str) -> Optional[Item]:
        """Alterna o status de conclusão de um item."""
        update_data = ItemUpdate(completed=completed)
        return await self.update_item(item_id, update_data, user_id)
