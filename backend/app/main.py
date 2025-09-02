from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from app.controllers.auth_controller import router as auth_router
from app.controllers.item_controller import router as item_router
from app.controllers.history_controller import router as history_router
from app.config import settings
from app.middleware.error_handler import (
    validation_exception_handler,
    http_exception_handler,
    general_exception_handler
)


def create_app() -> FastAPI:
    """Cria e configura a aplicação FastAPI."""
    app = FastAPI(
        title=settings.app_name,
        description="API para lista compartilhada em tempo real",
        version="1.0.0",
        debug=settings.debug
    )

    # Configuração CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3001"],  # Frontend React
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
        allow_headers=["*"],
    )

    # Handlers de erro personalizados
    app.add_exception_handler(
        RequestValidationError, validation_exception_handler
    )
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)

    # Inclusão dos routers
    app.include_router(auth_router)
    app.include_router(item_router)
    app.include_router(history_router)

    @app.get("/")
    async def root():
        """Endpoint raiz da API."""
        return {
            "message": "Bem-vindo à API de Lista Compartilhada",
            "version": "1.0.0",
            "docs": "/docs"
        }

    @app.get("/health")
    async def health_check():
        """Endpoint de verificação de saúde da API."""
        return {"status": "healthy", "service": "shared-list-api"}

    return app


app = create_app()
