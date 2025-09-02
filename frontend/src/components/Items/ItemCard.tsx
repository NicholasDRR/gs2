import React, { useState } from "react";
import { Edit, Trash2, CheckCircle, Circle, Clock } from "lucide-react";
import { Item, ItemUpdate } from "../../types";
import ItemForm from "./ItemForm";

interface ItemCardProps {
  item: Item;
  onToggleComplete: (itemId: string, completed: boolean) => Promise<void>;
  onDelete: (itemId: string) => Promise<void>;
  onUpdate: (itemId: string, data: ItemUpdate) => Promise<void>;
}

const ItemCard: React.FC<ItemCardProps> = ({
  item,
  onToggleComplete,
  onDelete,
  onUpdate,
}) => {
  const [isEditing, setIsEditing] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const priorityColors = {
    low: "bg-green-100 text-green-800",
    medium: "bg-yellow-100 text-yellow-800",
    high: "bg-red-100 text-red-800",
  };

  const priorityLabels = {
    low: "Baixa",
    medium: "Média",
    high: "Alta",
  };

  const handleToggleComplete = async () => {
    setIsLoading(true);
    try {
      await onToggleComplete(item.id, !item.completed);
    } finally {
      setIsLoading(false);
    }
  };

  const handleUpdate = async (data: ItemUpdate) => {
    try {
      await onUpdate(item.id, data);
      setIsEditing(false);
    } catch (error) {
      // Erro será tratado pelo componente pai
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

  if (isEditing) {
    return (
      <ItemForm
        item={item}
        onSubmit={handleUpdate}
        onCancel={() => setIsEditing(false)}
      />
    );
  }

  return (
    <div
      className={`bg-white p-6 rounded-lg shadow-sm border border-gray-200 ${
        item.completed ? "opacity-75" : ""
      }`}
    >
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <div className="flex items-center space-x-3 mb-2">
            <button
              onClick={handleToggleComplete}
              disabled={isLoading}
              className={`flex-shrink-0 ${
                item.completed ? "text-green-600" : "text-gray-400"
              } hover:text-green-600 transition-colors`}
            >
              {item.completed ? (
                <CheckCircle className="h-5 w-5" />
              ) : (
                <Circle className="h-5 w-5" />
              )}
            </button>

            <h3
              className={`text-lg font-medium ${
                item.completed ? "line-through text-gray-500" : "text-gray-900"
              }`}
            >
              {item.title}
            </h3>
          </div>

          {item.description && (
            <p
              className={`text-gray-600 mb-3 ${
                item.completed ? "line-through" : ""
              }`}
            >
              {item.description}
            </p>
          )}

          <div className="flex flex-wrap items-center gap-3 text-sm text-gray-500">
            <span
              className={`px-2 py-1 rounded-full text-xs font-medium ${
                priorityColors[item.priority]
              }`}
            >
              {priorityLabels[item.priority]}
            </span>

            <div className="flex items-center space-x-1">
              <Clock className="h-4 w-4" />
              <span>Criado: {formatDate(item.created_at)}</span>
            </div>

            {item.updated_at !== item.created_at && (
              <div className="flex items-center space-x-1">
                <Edit className="h-4 w-4" />
                <span>Editado: {formatDate(item.updated_at)}</span>
              </div>
            )}

            {item.completed && item.completed_at && (
              <div className="flex items-center space-x-1 text-green-600">
                <CheckCircle className="h-4 w-4" />
                <span>Concluído: {formatDate(item.completed_at)}</span>
              </div>
            )}
          </div>
        </div>

        <div className="flex items-center space-x-2 ml-4">
          <button
            onClick={() => setIsEditing(true)}
            className="p-2 text-gray-400 hover:text-gray-600 hover:bg-gray-100 rounded-md transition-colors"
            title="Editar item"
          >
            <Edit className="h-4 w-4" />
          </button>

          <button
            onClick={() => onDelete(item.id)}
            className="p-2 text-gray-400 hover:text-red-600 hover:bg-red-50 rounded-md transition-colors"
            title="Excluir item"
          >
            <Trash2 className="h-4 w-4" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default ItemCard;
