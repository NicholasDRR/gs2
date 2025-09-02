import { useState, useEffect, useCallback } from "react";
import { Item, ItemCreate, ItemUpdate } from "../types";
import api from "../services/api";
import { getErrorMessage } from "../utils/errorUtils";

export const useItems = () => {
  const [items, setItems] = useState<Item[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchItems = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await api.get<Item[]>("/items");
      setItems(response.data);
    } catch (err: any) {
      const errorMessage = getErrorMessage(err, "Erro ao carregar itens");
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchItems();
  }, [fetchItems]);

  const createItem = useCallback(async (itemData: ItemCreate) => {
    try {
      const response = await api.post<Item>("/items", itemData);
      setItems((prev) => [response.data, ...prev]);
      return response.data;
    } catch (err: any) {
      const errorMessage = getErrorMessage(err, "Erro ao criar item");
      throw new Error(errorMessage);
    }
  }, []);

  const updateItem = useCallback(
    async (itemId: string, itemData: ItemUpdate) => {
      try {
        const response = await api.put<Item>(`/items/${itemId}`, itemData);
        setItems((prev) =>
          prev.map((item) => (item.id === itemId ? response.data : item))
        );
        return response.data;
      } catch (err: any) {
        const errorMessage = getErrorMessage(err, "Erro ao atualizar item");
        throw new Error(errorMessage);
      }
    },
    []
  );

  const deleteItem = useCallback(async (itemId: string) => {
    try {
      await api.delete(`/items/${itemId}`);
      setItems((prev) => prev.filter((item) => item.id !== itemId));
    } catch (err: any) {
      const errorMessage = getErrorMessage(err, "Erro ao excluir item");
      throw new Error(errorMessage);
    }
  }, []);

  const toggleComplete = useCallback(
    async (itemId: string, completed: boolean) => {
      try {
        const response = await api.patch<Item>(`/items/${itemId}/complete`, {
          completed,
        });
        setItems((prev) =>
          prev.map((item) => (item.id === itemId ? response.data : item))
        );
        return response.data;
      } catch (err: any) {
        const errorMessage = getErrorMessage(err, "Erro ao alterar status");
        throw new Error(errorMessage);
      }
    },
    []
  );

  const refreshItems = useCallback(() => {
    fetchItems();
  }, [fetchItems]);

  return {
    items,
    loading,
    error,
    createItem,
    updateItem,
    deleteItem,
    toggleComplete,
    refreshItems,
  };
};
