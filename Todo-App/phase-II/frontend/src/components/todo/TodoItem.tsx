import React from 'react';
import { Task } from '../../../types';

interface TodoItemProps {
  task: Task;
  onToggle: () => void;
  onDelete: () => void;
}

const TodoItem: React.FC<TodoItemProps> = ({ task, onToggle, onDelete }) => {
  return (
    <div className={`border rounded-lg p-4 flex items-start justify-between ${task.completed ? 'bg-green-50' : 'bg-white'}`}>
      <div className="flex items-start">
        <input
          type="checkbox"
          checked={task.completed}
          onChange={onToggle}
          className="mt-1 mr-3 h-5 w-5 text-blue-600 rounded focus:ring-blue-500"
        />
        <div>
          <h3 className={`font-medium ${task.completed ? 'line-through text-gray-500' : 'text-gray-800'}`}>
            {task.title}
          </h3>
          {task.description && (
            <p className={`mt-1 text-sm ${task.completed ? 'line-through text-gray-400' : 'text-gray-600'}`}>
              {task.description}
            </p>
          )}
          <div className="mt-2 text-xs text-gray-500">
            Created: {new Date(task.created_at).toLocaleDateString()}
          </div>
        </div>
      </div>
      <button
        onClick={onDelete}
        className="text-red-500 hover:text-red-700 ml-4"
        aria-label="Delete task"
      >
        <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
          <path
            fillRule="evenodd"
            d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm4 0a1 1 0 012 0v6a1 1 0 11-2 0V8z"
            clipRule="evenodd"
          />
        </svg>
      </button>
    </div>
  );
};

export default TodoItem;