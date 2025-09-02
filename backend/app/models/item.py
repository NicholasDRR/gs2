from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ItemBase(BaseModel):
    """Modelo base para item da lista."""
    title: str = Field(..., min_length=1, max_length=200, 
                       description="Título do item")
    description: Optional[str] = Field(None, max_length=1000, 
                                      description="Descrição do item")
    priority: str = Field(default="medium", 
                         description="Prioridade do item (low, medium, high)")


class ItemCreate(ItemBase):
    """Modelo para criação de item."""
    pass


class ItemUpdate(BaseModel):
    """Modelo para atualização de item."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    priority: Optional[str] = Field(None)
    completed: Optional[bool] = Field(None)


class ItemInDB(ItemBase):
    """Modelo de item no banco de dados."""
    id: str = Field(..., alias="_id")
    created_by: str = Field(..., description="ID do usuário que criou")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    updated_by: Optional[str] = Field(None, description="ID do usuário que editou")
    completed: bool = Field(default=False, description="Status de conclusão")
    completed_at: Optional[datetime] = Field(None, description="Data de conclusão")


class Item(ItemBase):
    """Modelo de item para resposta da API."""
    id: str = Field(..., description="ID único do item")
    created_by: str = Field(..., description="ID do usuário que criou")
    created_at: datetime = Field(..., description="Data de criação")
    updated_at: datetime = Field(..., description="Data de atualização")
    updated_by: Optional[str] = Field(None, description="ID do usuário que editou")
    completed: bool = Field(..., description="Status de conclusão")
    completed_at: Optional[datetime] = Field(None, description="Data de conclusão")
