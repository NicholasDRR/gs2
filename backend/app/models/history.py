from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class ActionType(str, Enum):
    """Tipos de ações que podem ser registradas no histórico."""
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    COMPLETE = "complete"
    UNCOMPLETE = "uncomplete"


class HistoryBase(BaseModel):
    """Modelo base para histórico."""
    action: ActionType = Field(..., description="Tipo de ação realizada")
    item_id: str = Field(..., description="ID do item afetado")
    user_id: str = Field(..., description="ID do usuário que realizou a ação")
    details: str = Field(..., description="Detalhes da ação realizada")


class HistoryCreate(HistoryBase):
    """Modelo para criação de registro de histórico."""
    item_title: str = Field(..., description="Título do item no momento da ação")
    username: str = Field(..., description="Nome do usuário que realizou a ação")


class HistoryInDB(HistoryBase):
    """Modelo de histórico no banco de dados."""
    id: str = Field(..., alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    item_title: str = Field(..., description="Título do item no momento da ação")
    username: str = Field(..., description="Nome do usuário que realizou a ação")


class History(HistoryBase):
    """Modelo de histórico para resposta da API."""
    id: str = Field(..., description="ID único do registro")
    created_at: datetime = Field(..., description="Data e hora da ação")
    item_title: str = Field(..., description="Título do item no momento da ação")
    username: str = Field(..., description="Nome do usuário que realizou a ação")
