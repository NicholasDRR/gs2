/**
 * Extrai mensagem de erro amigável da resposta da API
 */
export const getErrorMessage = (
  error: any,
  defaultMessage: string = "Ocorreu um erro"
): string => {
  // Se é uma string, retorna diretamente
  if (typeof error === "string") {
    return error;
  }

  // Se tem response.data.message (formato novo)
  if (error?.response?.data?.message) {
    return error.response.data.message;
  }

  // Se tem response.data.detail (formato antigo)
  if (error?.response?.data?.detail) {
    return error.response.data.detail;
  }

  // Se tem response.data (array de erros de validação)
  if (error?.response?.data && Array.isArray(error.response.data)) {
    const messages = error.response.data
      .map((err: any) => {
        if (err.msg) {
          // Mapear mensagens técnicas para amigáveis
          if (err.msg.includes("String should have at least")) {
            if (err.loc?.includes("password")) {
              return "A senha deve ter pelo menos 6 caracteres";
            }
            if (err.loc?.includes("username")) {
              return "O nome de usuário deve ter pelo menos 3 caracteres";
            }
            return "O campo é muito curto";
          }
          if (err.msg.includes("String should have at most")) {
            return "O campo é muito longo";
          }
          if (err.msg.includes("field required")) {
            return "Este campo é obrigatório";
          }
          if (err.msg.includes("value_error.email")) {
            return "Por favor, insira um email válido";
          }
          return err.msg;
        }
        return null;
      })
      .filter(Boolean);

    if (messages.length > 0) {
      return messages.join(". ");
    }
  }

  // Se tem message direto
  if (error?.message) {
    return error.message;
  }

  // Fallback para mensagem padrão
  return defaultMessage;
};

/**
 * Verifica se o erro é de validação
 */
export const isValidationError = (error: any): boolean => {
  return (
    error?.response?.status === 422 ||
    error?.response?.data?.code === "VALIDATION_ERROR"
  );
};

/**
 * Verifica se o erro é de autenticação
 */
export const isAuthError = (error: any): boolean => {
  return error?.response?.status === 401 || error?.response?.status === 403;
};
