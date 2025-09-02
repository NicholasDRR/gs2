import React, { useState, useEffect } from "react";
import {
  Clock,
  User,
  FileText,
  Edit,
  Trash2,
  CheckCircle,
  Circle,
} from "lucide-react";
import { History } from "../../types";
import api from "../../services/api";
import { getErrorMessage } from "../../utils/errorUtils";

const HistoryList: React.FC = () => {
  const [history, setHistory] = useState<History[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      setLoading(true);
      const response = await api.get<History[]>("/history");
      setHistory(response.data);
    } catch (err: any) {
      const errorMessage = getErrorMessage(err, "Erro ao carregar histórico");
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  const getActionIcon = (action: string) => {
    switch (action) {
      case "create":
        return <FileText className="h-4 w-4 text-green-600" />;
      case "update":
        return <Edit className="h-4 w-4 text-blue-600" />;
      case "delete":
        return <Trash2 className="h-4 w-4 text-red-600" />;
      case "complete":
        return <CheckCircle className="h-4 w-4 text-green-600" />;
      case "uncomplete":
        return <Circle className="h-4 w-4 text-yellow-600" />;
      default:
        return <FileText className="h-4 w-4 text-gray-600" />;
    }
  };

  const getActionLabel = (action: string) => {
    switch (action) {
      case "create":
        return "Criou";
      case "update":
        return "Editou";
      case "delete":
        return "Removeu";
      case "complete":
        return "Marcou como concluído";
      case "uncomplete":
        return "Desmarcou como concluído";
      default:
        return action;
    }
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString("pt-BR", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-md">
        Erro ao carregar histórico: {error}
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900">
          Histórico de Mudanças
        </h2>
        <p className="text-gray-600">
          Acompanhe todas as alterações realizadas na lista compartilhada
        </p>
      </div>

      {history.length === 0 ? (
        <div className="text-center py-12">
          <div className="text-gray-400 text-6xl mb-4">📋</div>
          <h3 className="text-lg font-medium text-gray-900 mb-2">
            Nenhum histórico encontrado
          </h3>
          <p className="text-gray-600">
            O histórico aparecerá aqui quando você começar a usar a lista.
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {history.map((entry) => (
            <div
              key={entry.id}
              className="bg-white p-4 rounded-lg shadow-sm border border-gray-200"
            >
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 mt-1">
                  {getActionIcon(entry.action)}
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex items-center space-x-2 mb-1">
                    <span className="text-sm font-medium text-gray-900">
                      {entry.username}
                    </span>
                    <span className="text-sm text-gray-500">
                      {getActionLabel(entry.action)}
                    </span>
                    <span className="text-sm font-medium text-gray-900">
                      "{entry.item_title}"
                    </span>
                  </div>

                  {entry.details && (
                    <p className="text-sm text-gray-600 mb-2">
                      {entry.details}
                    </p>
                  )}

                  <div className="flex items-center space-x-4 text-xs text-gray-500">
                    <div className="flex items-center space-x-1">
                      <Clock className="h-3 w-3" />
                      <span>{formatDate(entry.created_at)}</span>
                    </div>

                    <div className="flex items-center space-x-1">
                      <User className="h-3 w-3" />
                      <span>ID: {entry.item_id}</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default HistoryList;
