from typing import List, Optional
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from bson import ObjectId
from app.models.history import History, HistoryCreate
from app.config import settings


class HistoryRepository:
    """Repositório para operações de histórico no MongoDB."""
    
    def __init__(self, client: AsyncIOMotorClient):
        self.client = client
        self.database = self.client[settings.database_name]
        self.collection = self.database.history
    
    async def create_history(self, history_data: HistoryCreate) -> History:
        """Cria um novo registro de histórico."""
        history_dict = history_data.dict()
        history_dict["created_at"] = datetime.utcnow()
        
        result = await self.collection.insert_one(history_dict)
        history_dict["_id"] = str(result.inserted_id)
        
        return History(**{**history_dict, "id": history_dict["_id"]})
    
    async def get_all_history(self, limit: int = 100) -> List[History]:
        """Busca todo o histórico ordenado por data (mais recente primeiro)."""
        cursor = self.collection.find({}).sort("created_at", -1).limit(limit)
        history_list = []
        
        async for history_doc in cursor:
            history_doc["id"] = str(history_doc["_id"])
            history_list.append(History(**history_doc))
        
        return history_list
    
    async def get_history_by_item(self, item_id: str, limit: int = 50) -> List[History]:
        """Busca histórico de um item específico."""
        cursor = self.collection.find({"item_id": item_id}).sort("created_at", -1).limit(limit)
        history_list = []
        
        async for history_doc in cursor:
            history_doc["id"] = str(history_doc["_id"])
            history_list.append(History(**history_doc))
        
        return history_list
    
    async def get_history_by_user(self, user_id: str, limit: int = 50) -> List[History]:
        """Busca histórico de um usuário específico."""
        cursor = self.collection.find({"user_id": user_id}).sort("created_at", -1).limit(limit)
        history_list = []
        
        async for history_doc in cursor:
            history_doc["id"] = str(history_doc["_id"])
            history_list.append(History(**history_doc))
        
        return history_list
