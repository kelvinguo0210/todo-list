/**
 * Statistics component for displaying todo counts
 */
import React from 'react';
import { TodoStats as TodoStatsType } from '../types/todo';

interface TodoStatsProps {
  stats: TodoStatsType | null;
}

export const TodoStats: React.FC<TodoStatsProps> = ({ stats }) => {
  if (!stats) {
    return null;
  }

  return (
    <div className="todo-stats">
      <div className="stat-item">
        <span className="stat-label">Total</span>
        <span className="stat-value">{stats.total}</span>
      </div>
      <div className="stat-item">
        <span className="stat-label">Completed</span>
        <span className="stat-value stat-completed">{stats.completed}</span>
      </div>
      <div className="stat-item">
        <span className="stat-label">Pending</span>
        <span className="stat-value stat-pending">{stats.pending}</span>
      </div>
    </div>
  );
};
