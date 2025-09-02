from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from app.config import settings
from app.models.user import TokenData


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Cria um token de acesso JWT.
    
    Args:
        data: Dados a serem codificados no token
        expires_delta: Tempo de expiração personalizado
        
    Returns:
        str: Token JWT codificado
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.access_token_expire_minutes
        )
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.secret_key, 
        algorithm=settings.algorithm
    )
    return encoded_jwt


def verify_token(token: str) -> Optional[TokenData]:
    """
    Verifica e decodifica um token JWT.
    
    Args:
        token: Token JWT a ser verificado
        
    Returns:
        TokenData: Dados decodificados do token ou None se inválido
    """
    try:
        payload = jwt.decode(
            token, 
            settings.secret_key, 
            algorithms=[settings.algorithm]
        )
        email: str = payload.get("sub")
        user_id: str = payload.get("user_id")
        
        if email is None or user_id is None:
            return None
            
        return TokenData(email=email, user_id=user_id)
    except JWTError:
        return None


def decode_access_token(token: str) -> dict:
    """
    Decodifica um token JWT e retorna o payload.
    
    Args:
        token: Token JWT a ser decodificado
        
    Returns:
        dict: Payload decodificado do token
        
    Raises:
        JWTError: Se o token for inválido
    """
    return jwt.decode(
        token, 
        settings.secret_key, 
        algorithms=[settings.algorithm]
    )
