/**
 * Custom React hook for managing todos
 */
import { useState, useEffect, useCallback } from 'react';
import { todoApi } from '../services/api';
import { Todo, TodoCreate, TodoUpdate, TodoStats } from '../types/todo';

interface UseTodosResult {
  todos: Todo[];
  stats: TodoStats | null;
  loading: boolean;
  error: string | null;
  fetchTodos: (completed?: boolean) => Promise<void>;
  createTodo: (data: TodoCreate) => Promise<void>;
  updateTodo: (id: number, data: TodoUpdate) => Promise<void>;
  deleteTodo: (id: number) => Promise<void>;
  toggleTodo: (id: number) => Promise<void>;
}

export const useTodos = (): UseTodosResult => {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [stats, setStats] = useState<TodoStats | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const fetchTodos = useCallback(async (completed?: boolean) => {
    setLoading(true);
    setError(null);
    try {
      const data = await todoApi.getTodos(completed);
      setTodos(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch todos');
    } finally {
      setLoading(false);
    }
  }, []);

  const fetchStats = useCallback(async () => {
    try {
      const data = await todoApi.getStats();
      setStats(data);
    } catch (err) {
      console.error('Failed to fetch stats:', err);
    }
  }, []);

  const createTodo = useCallback(async (data: TodoCreate) => {
    setError(null);
    try {
      await todoApi.createTodo(data);
      await fetchTodos();
      await fetchStats();
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to create todo';
      setError(message);
      throw err;
    }
  }, [fetchTodos, fetchStats]);

  const updateTodo = useCallback(async (id: number, data: TodoUpdate) => {
    setError(null);
    try {
      await todoApi.updateTodo(id, data);
      await fetchTodos();
      await fetchStats();
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to update todo';
      setError(message);
      throw err;
    }
  }, [fetchTodos, fetchStats]);

  const deleteTodo = useCallback(async (id: number) => {
    setError(null);
    try {
      await todoApi.deleteTodo(id);
      await fetchTodos();
      await fetchStats();
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to delete todo';
      setError(message);
      throw err;
    }
  }, [fetchTodos, fetchStats]);

  const toggleTodo = useCallback(async (id: number) => {
    const todo = todos.find(t => t.id === id);
    if (!todo) return;

    await updateTodo(id, { completed: !todo.completed });
  }, [todos, updateTodo]);

  useEffect(() => {
    fetchTodos();
    fetchStats();
  }, [fetchTodos, fetchStats]);

  return {
    todos,
    stats,
    loading,
    error,
    fetchTodos,
    createTodo,
    updateTodo,
    deleteTodo,
    toggleTodo,
  };
};
