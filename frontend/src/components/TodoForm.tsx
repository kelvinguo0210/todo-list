/**
 * Form component for creating and editing todos
 */
import React, { useState } from 'react';
import { TodoCreate } from '../types/todo';

interface TodoFormProps {
  onSubmit: (data: TodoCreate) => Promise<void>;
}

export const TodoForm: React.FC<TodoFormProps> = ({ onSubmit }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      return;
    }

    setSubmitting(true);
    try {
      await onSubmit({
        title: title.trim(),
        description: description.trim() || undefined,
        completed: false,
      });
      setTitle('');
      setDescription('');
    } catch (error) {
      console.error('Failed to create todo:', error);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="todo-form">
      <div className="form-group">
        <input
          type="text"
          className="form-input"
          placeholder="What needs to be done?"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          disabled={submitting}
          required
          maxLength={255}
        />
      </div>
      <div className="form-group">
        <textarea
          className="form-textarea"
          placeholder="Description (optional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          disabled={submitting}
          rows={3}
          maxLength={1000}
        />
      </div>
      <button type="submit" className="btn btn-primary" disabled={submitting || !title.trim()}>
        {submitting ? 'Adding...' : 'Add Todo'}
      </button>
    </form>
  );
};
