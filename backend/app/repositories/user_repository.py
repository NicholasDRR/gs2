from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional, List
from app.models.user import UserCreate, UserInDB, User
from app.utils.password_utils import get_password_hash
from app.config import settings


class UserRepository:
    """Repositório para operações de usuário no MongoDB."""
    
    def __init__(self, client: AsyncIOMotorClient):
        self.client = client
        self.db = client[settings.database_name]
        self.collection = self.db.users
    
    async def create_user(self, user: UserCreate) -> UserInDB:
        """
        Cria um novo usuário no banco de dados.
        
        Args:
            user: Dados do usuário a ser criado
            
        Returns:
            UserInDB: Usuário criado com ID e hash da senha
        """
        from datetime import datetime
        
        user_dict = user.dict()
        user_dict["hashed_password"] = get_password_hash(
            user_dict.pop("password")
        )
        user_dict["created_at"] = datetime.utcnow()
        user_dict["updated_at"] = datetime.utcnow()
        user_dict["is_active"] = True
        
        result = await self.collection.insert_one(user_dict)
        user_dict["_id"] = str(result.inserted_id)
        
        return UserInDB(**user_dict)
    
    async def get_user_by_email(self, email: str) -> Optional[UserInDB]:
        """
        Busca usuário por email.
        
        Args:
            email: Email do usuário
            
        Returns:
            UserInDB: Usuário encontrado ou None
        """
        user_dict = await self.collection.find_one({"email": email})
        if user_dict:
            user_dict["_id"] = str(user_dict["_id"])
            return UserInDB(**user_dict)
        return None
    
    async def get_user_by_id(self, user_id: str) -> Optional[UserInDB]:
        """
        Busca usuário por ID.
        
        Args:
            user_id: ID do usuário
            
        Returns:
            UserInDB: Usuário encontrado ou None
        """
        from bson import ObjectId
        
        try:
            user_dict = await self.collection.find_one(
                {"_id": ObjectId(user_id)}
            )
            if user_dict:
                user_dict["_id"] = str(user_dict["_id"])
                return UserInDB(**user_dict)
        except Exception:
            pass
        return None
    
    async def get_all_users(self) -> List[User]:
        """
        Retorna todos os usuários ativos.
        
        Returns:
            List[User]: Lista de usuários ativos
        """
        users = []
        cursor = self.collection.find({"is_active": True})
        
        async for user_dict in cursor:
            user_dict["_id"] = str(user_dict["_id"])
            users.append(User(**user_dict))
        
        return users
