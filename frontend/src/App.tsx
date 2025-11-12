/**
 * Main application component
 */
import React, { useState, useEffect } from 'react';
import { useTodos } from './hooks/useTodos';
import { TodoForm } from './components/TodoForm';
import { TodoList } from './components/TodoList';
import { TodoStats } from './components/TodoStats';
import { TodoFilter } from './components/TodoFilter';
import './App.css';

type FilterType = 'all' | 'active' | 'completed';

const App: React.FC = () => {
  const {
    todos,
    stats,
    loading,
    error,
    fetchTodos,
    createTodo,
    deleteTodo,
    toggleTodo,
  } = useTodos();

  const [filter, setFilter] = useState<FilterType>('all');

  useEffect(() => {
    // Fetch todos based on filter
    const completed = filter === 'all' ? undefined : filter === 'completed';
    fetchTodos(completed);
  }, [filter, fetchTodos]);

  const handleFilterChange = (newFilter: FilterType) => {
    setFilter(newFilter);
  };

  return (
    <div className="app">
      <div className="container">
        <header className="app-header">
          <h1>Todo List</h1>
          <p className="subtitle">A 3-tier application with FastAPI and React</p>
        </header>

        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        <TodoStats stats={stats} />

        <div className="main-content">
          <section className="form-section">
            <h2>Add New Todo</h2>
            <TodoForm onSubmit={createTodo} />
          </section>

          <section className="list-section">
            <div className="list-header">
              <h2>Your Todos</h2>
              <TodoFilter filter={filter} onFilterChange={handleFilterChange} />
            </div>
            <TodoList
              todos={todos}
              loading={loading}
              onToggle={toggleTodo}
              onDelete={deleteTodo}
            />
          </section>
        </div>
      </div>
    </div>
  );
};

export default App;
