from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


def get_friendly_error_message(error: RequestValidationError) -> str:
    """Converte erros de validação do Pydantic em mensagens amigáveis."""
    errors = []
    
    for error_detail in error.errors():
        field = error_detail.get("loc", [])[-1] if error_detail.get("loc") else "campo"
        error_type = error_detail.get("type", "")
        message = error_detail.get("msg", "")
        
        # Mapear tipos de erro para mensagens amigáveis
        if error_type == "string_too_short":
            if field == "password":
                errors.append("A senha deve ter pelo menos 6 caracteres")
            elif field == "username":
                errors.append("O nome de usuário deve ter pelo menos 3 caracteres")
            else:
                errors.append(f"O campo {field} é muito curto")
        
        elif error_type == "string_too_long":
            if field == "username":
                errors.append("O nome de usuário deve ter no máximo 50 caracteres")
            else:
                errors.append(f"O campo {field} é muito longo")
        
        elif error_type == "value_error.email":
            errors.append("Por favor, insira um email válido")
        
        elif error_type == "missing":
            if field == "email":
                errors.append("O email é obrigatório")
            elif field == "username":
                errors.append("O nome de usuário é obrigatório")
            elif field == "password":
                errors.append("A senha é obrigatória")
            elif field == "title":
                errors.append("O título é obrigatório")
            else:
                errors.append(f"O campo {field} é obrigatório")
        
        elif error_type == "type_error.str":
            errors.append(f"O campo {field} deve ser um texto")
        
        elif error_type == "type_error.integer":
            errors.append(f"O campo {field} deve ser um número")
        
        elif error_type == "value_error.any_str.min_length":
            errors.append(f"O campo {field} é muito curto")
        
        elif error_type == "value_error.any_str.max_length":
            errors.append(f"O campo {field} é muito longo")
        
        else:
            # Fallback para mensagem genérica
            if message:
                errors.append(message)
            else:
                errors.append(f"Erro de validação no campo {field}")
    
    return ". ".join(errors) if errors else "Erro de validação nos dados enviados"


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handler para erros de validação do Pydantic."""
    friendly_message = get_friendly_error_message(exc)
    
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": friendly_message,
            "code": "VALIDATION_ERROR"
        }
    )


async def http_exception_handler(request: Request, exc: HTTPException):
    """Handler para exceções HTTP."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail,
            "code": "HTTP_ERROR"
        }
    )


async def general_exception_handler(request: Request, exc: Exception):
    """Handler para exceções gerais."""
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Ocorreu um erro interno. Tente novamente mais tarde.",
            "code": "INTERNAL_ERROR"
        }
    )
