from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação carregadas de variáveis de ambiente."""
    
    # Configurações do MongoDB
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "shared_list_db"
    
    # Configurações JWT
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Configurações da aplicação
    app_name: str = "Shared List API"
    debug: bool = True
    
    class Config:
        env_file = ".env"


settings = Settings()
