/**
 * API service for Todo operations
 */
import axios, { AxiosInstance } from 'axios';
import { Todo, TodoCreate, TodoUpdate, TodoStats } from '../types/todo';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

class TodoApiService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
      timeout: 10000,
    });

    // Add response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response) {
          // Server responded with error status
          const message = error.response.data?.detail || 'An error occurred';
          throw new Error(message);
        } else if (error.request) {
          // Request was made but no response received
          throw new Error('Unable to reach the server. Please check your connection.');
        } else {
          // Something else happened
          throw new Error('An unexpected error occurred');
        }
      }
    );
  }

  /**
   * Get all todos with optional filtering
   */
  async getTodos(completed?: boolean): Promise<Todo[]> {
    const params = completed !== undefined ? { completed } : {};
    const response = await this.client.get<Todo[]>('/todos/', { params });
    return response.data;
  }

  /**
   * Get a specific todo by ID
   */
  async getTodo(id: number): Promise<Todo> {
    const response = await this.client.get<Todo>(`/todos/${id}`);
    return response.data;
  }

  /**
   * Create a new todo
   */
  async createTodo(data: TodoCreate): Promise<Todo> {
    const response = await this.client.post<Todo>('/todos/', data);
    return response.data;
  }

  /**
   * Update an existing todo
   */
  async updateTodo(id: number, data: TodoUpdate): Promise<Todo> {
    const response = await this.client.put<Todo>(`/todos/${id}`, data);
    return response.data;
  }

  /**
   * Delete a todo
   */
  async deleteTodo(id: number): Promise<void> {
    await this.client.delete(`/todos/${id}`);
  }

  /**
   * Get todo statistics
   */
  async getStats(): Promise<TodoStats> {
    const response = await this.client.get<TodoStats>('/todos/stats');
    return response.data;
  }
}

export const todoApi = new TodoApiService();
