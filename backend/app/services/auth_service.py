from datetime import timedelta
from typing import Optional
from app.repositories.user_repository import UserRepository
from app.models.user import UserCreate, User, UserLogin, Token
from app.utils.password_utils import verify_password
from app.utils.jwt_utils import create_access_token, decode_access_token
from app.config import settings


class AuthService:
    """Serviço para operações de autenticação."""
    
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
    
    async def register_user(self, user_data: UserCreate) -> User:
        """
        Registra um novo usuário no sistema.
        
        Args:
            user_data: Dados do usuário a ser registrado
            
        Returns:
            User: Usuário criado (sem senha)
            
        Raises:
            ValueError: Se o email já estiver em uso
        """
        # Verifica se o usuário já existe
        existing_user = await self.user_repository.get_user_by_email(
            user_data.email
        )
        if existing_user:
            raise ValueError("Email já está em uso")
        
        # Cria o usuário
        user_in_db = await self.user_repository.create_user(user_data)
        
        # Retorna usuário sem senha
        return User(
            id=user_in_db.id,
            email=user_in_db.email,
            username=user_in_db.username,
            created_at=user_in_db.created_at,
            updated_at=user_in_db.updated_at,
            is_active=user_in_db.is_active
        )
    
    async def authenticate_user(self, user_data: UserLogin) -> Optional[User]:
        """
        Autentica um usuário com email e senha.
        
        Args:
            user_data: Dados de login do usuário
            
        Returns:
            User: Usuário autenticado ou None se falhar
        """
        user = await self.user_repository.get_user_by_email(user_data.email)
        if not user:
            return None
        
        if not verify_password(user_data.password, user.hashed_password):
            return None
        
        if not user.is_active:
            return None
        
        return User(
            id=user.id,
            email=user.email,
            username=user.username,
            created_at=user.created_at,
            updated_at=user.updated_at,
            is_active=user.is_active
        )
    
    def create_user_token(self, user: User) -> Token:
        """
        Cria um token de acesso para o usuário.
        
        Args:
            user: Usuário para o qual criar o token
            
        Returns:
            Token: Token de acesso criado
        """
        access_token_expires = timedelta(
            minutes=settings.access_token_expire_minutes
        )
        access_token = create_access_token(
            data={"sub": user.email, "user_id": user.id},
            expires_delta=access_token_expires
        )
        
        return Token(access_token=access_token, token_type="bearer")
    
    async def get_current_user(self, token: str) -> Optional[User]:
        """
        Obtém o usuário atual baseado no token JWT.
        
        Args:
            token: Token JWT de autenticação
            
        Returns:
            User: Usuário autenticado ou None se o token for inválido
        """
        try:
            payload = decode_access_token(token)
            email = payload.get("sub")
            user_id = payload.get("user_id")
            
            if not email or not user_id:
                return None
            
            user = await self.user_repository.get_user_by_email(email)
            if not user or user.id != user_id:
                return None
            
            return User(
                id=user.id,
                email=user.email,
                username=user.username,
                created_at=user.created_at,
                updated_at=user.updated_at,
                is_active=user.is_active
            )
        except Exception:
            return None
