from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Modelo base para usuário."""
    email: EmailStr = Field(..., description="Email do usuário")
    username: str = Field(..., min_length=3, max_length=50, description="Nome de usuário (3-50 caracteres)")


class UserCreate(UserBase):
    """Modelo para criação de usuário."""
    password: str = Field(..., min_length=6, description="Senha do usuário (mínimo 6 caracteres)")


class UserUpdate(BaseModel):
    """Modelo para atualização de usuário."""
    email: Optional[EmailStr] = Field(None, description="Email do usuário")
    username: Optional[str] = Field(None, min_length=3, max_length=50, description="Nome de usuário (3-50 caracteres)")
    password: Optional[str] = Field(None, min_length=6, description="Senha do usuário (mínimo 6 caracteres)")


class UserInDB(UserBase):
    """Modelo de usuário no banco de dados."""
    id: str = Field(..., alias="_id", description="ID único do usuário")
    hashed_password: str = Field(..., description="Senha criptografada")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Data de criação")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Data de atualização")
    is_active: bool = Field(default=True, description="Status ativo do usuário")


class User(UserBase):
    """Modelo de usuário para resposta da API."""
    id: str = Field(..., description="ID único do usuário")
    created_at: datetime = Field(..., description="Data de criação")
    updated_at: datetime = Field(..., description="Data de atualização")
    is_active: bool = Field(..., description="Status ativo do usuário")


class UserLogin(BaseModel):
    """Modelo para login de usuário."""
    email: EmailStr = Field(..., description="Email do usuário")
    password: str = Field(..., description="Senha do usuário")


class Token(BaseModel):
    """Modelo para token de autenticação."""
    access_token: str = Field(..., description="Token de acesso JWT")
    token_type: str = Field(default="bearer", description="Tipo do token")


class TokenData(BaseModel):
    """Modelo para dados do token decodificado."""
    email: Optional[str] = Field(None, description="Email do usuário")
    user_id: Optional[str] = Field(None, description="ID do usuário")
