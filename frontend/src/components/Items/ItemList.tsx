import React, { useState } from "react";
import { Plus, Filter } from "lucide-react";
import { ItemCreate, ItemUpdate } from "../../types";
import ItemForm from "./ItemForm";
import ItemCard from "./ItemCard";
import { useItems } from "../../hooks/useItems";

const ItemList: React.FC = () => {
  const [showForm, setShowForm] = useState(false);
  const [filterPriority, setFilterPriority] = useState<string>("all");
  const [filterCompleted, setFilterCompleted] = useState<string>("all");

  const {
    items,
    loading,
    error,
    createItem,
    updateItem,
    deleteItem,
    toggleComplete,
  } = useItems();

  const filteredItems = items.filter((item) => {
    if (filterPriority !== "all" && item.priority !== filterPriority)
      return false;
    if (filterCompleted === "completed" && !item.completed) return false;
    if (filterCompleted === "pending" && item.completed) return false;
    return true;
  });

  const handleCreateItem = async (itemData: ItemCreate | ItemUpdate) => {
    try {
      if ("title" in itemData && itemData.title) {
        await createItem(itemData as ItemCreate);
        setShowForm(false);
      }
    } catch (error) {
      // Erro será tratado pelo hook useItems
    }
  };

  const handleToggleComplete = async (itemId: string, completed: boolean) => {
    try {
      await toggleComplete(itemId, completed);
    } catch (error) {
      // Erro será tratado pelo hook useItems
    }
  };

  const handleDeleteItem = async (itemId: string) => {
    if (window.confirm("Tem certeza que deseja excluir este item?")) {
      try {
        await deleteItem(itemId);
      } catch (error) {
        // Erro será tratado pelo hook useItems
      }
    }
  };

  const handleUpdateItem = async (itemId: string, itemData: ItemUpdate) => {
    try {
      await updateItem(itemId, itemData);
    } catch (error) {
      // Erro será tratado pelo hook useItems
    }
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
        Erro ao carregar itens: {error}
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header e Filtros */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center space-y-4 sm:space-y-0">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">
            Lista Compartilhada
          </h2>
          <p className="text-gray-600">
            Gerencie itens com sua equipe em tempo real
          </p>
        </div>

        <button
          onClick={() => setShowForm(true)}
          className="flex items-center space-x-2 bg-indigo-600 text-white px-4 py-2 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500"
        >
          <Plus className="h-4 w-4" />
          <span>Novo Item</span>
        </button>
      </div>

      {/* Filtros */}
      <div className="bg-white p-4 rounded-lg shadow-sm border border-gray-200">
        <div className="flex items-center space-x-4">
          <Filter className="h-5 w-5 text-gray-400" />

          <div className="flex space-x-4">
            <select
              value={filterPriority}
              onChange={(e) => setFilterPriority(e.target.value)}
              className="border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              <option value="all">Todas as prioridades</option>
              <option value="low">Baixa</option>
              <option value="medium">Média</option>
              <option value="high">Alta</option>
            </select>

            <select
              value={filterCompleted}
              onChange={(e) => setFilterCompleted(e.target.value)}
              className="border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
            >
              <option value="all">Todos os status</option>
              <option value="pending">Pendentes</option>
              <option value="completed">Concluídos</option>
            </select>
          </div>
        </div>
      </div>

      {/* Formulário de criação */}
      {showForm && (
        <ItemForm
          onSubmit={handleCreateItem}
          onCancel={() => setShowForm(false)}
        />
      )}

      {/* Lista de itens */}
      <div className="space-y-4">
        {filteredItems.length === 0 ? (
          <div className="text-center py-12">
            <div className="text-gray-400 text-6xl mb-4">📝</div>
            <h3 className="text-lg font-medium text-gray-900 mb-2">
              Nenhum item encontrado
            </h3>
            <p className="text-gray-600">
              {items.length === 0
                ? "Comece criando seu primeiro item!"
                : "Tente ajustar os filtros para ver mais itens."}
            </p>
          </div>
        ) : (
          filteredItems.map((item) => (
            <ItemCard
              key={item.id}
              item={item}
              onToggleComplete={handleToggleComplete}
              onDelete={handleDeleteItem}
              onUpdate={handleUpdateItem}
            />
          ))
        )}
      </div>
    </div>
  );
};

export default ItemList;
