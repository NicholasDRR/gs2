from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer
from app.services.auth_service import AuthService
from app.models.user import UserCreate, User, UserLogin, Token
from app.repositories.user_repository import UserRepository


router = APIRouter(prefix="/auth", tags=["autenticação"])
security = HTTPBearer(auto_error=False)


async def get_user_repository() -> UserRepository:
    """Dependency para obter repositório de usuário."""
    from motor.motor_asyncio import AsyncIOMotorClient
    from app.config import settings
    
    client = AsyncIOMotorClient(settings.mongodb_url)
    return UserRepository(client)


async def get_auth_service(
    user_repo: UserRepository = Depends(get_user_repository)
) -> AuthService:
    """Dependency para obter serviço de autenticação."""
    return AuthService(user_repo)


async def get_token_from_request(request: Request) -> str:
    """Extrai o token do header Authorization."""
    authorization = request.headers.get("Authorization")
    if not authorization:
        return None
    
    if not authorization.startswith("Bearer "):
        return None
    
    return authorization.split(" ")[1]


@router.post("/register", response_model=User, 
             status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    Registra um novo usuário no sistema.
    
    Args:
        user_data: Dados do usuário a ser registrado
        auth_service: Serviço de autenticação
        
    Returns:
        User: Usuário criado
        
    Raises:
        HTTPException: Se o email já estiver em uso
    """
    try:
        user = await auth_service.register_user(user_data)
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.post("/login", response_model=Token)
async def login(
    user_data: UserLogin,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    Autentica um usuário e retorna token de acesso.
    
    Args:
        user_data: Dados de login do usuário
        auth_service: Serviço de autenticação
        
    Returns:
        Token: Token de acesso JWT
        
    Raises:
        HTTPException: Se as credenciais forem inválidas
    """
    try:
        user = await auth_service.authenticate_user(user_data)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email ou senha incorretos",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        token = auth_service.create_user_token(user)
        return token
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno do servidor"
        )


@router.get("/me", response_model=User)
async def get_current_user(
    request: Request,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    Retorna informações do usuário autenticado.
    
    Args:
        request: Request HTTP com headers
        auth_service: Serviço de autenticação
        
    Returns:
        User: Usuário autenticado
        
    Raises:
        HTTPException: Se o token for inválido
    """
    try:
        # Extrair token do header
        token = await get_token_from_request(request)
        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token não fornecido",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        user = await auth_service.get_current_user(token)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token inválido",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return user
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )
