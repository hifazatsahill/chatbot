import React, { useState, useEffect } from 'react';
import { Task, TaskContextType } from '../../../types';
import { useTask } from '../../../lib/taskContext';
import TodoItem from './TodoItem';
import TodoForm from './TodoForm';

const TodoList: React.FC = () => {
  const { tasks, loading, error, fetchTasks, createTask, deleteTask, toggleTaskCompletion } = useTask();
  const [showForm, setShowForm] = useState(false);

  useEffect(() => {
    fetchTasks();
  }, []);

  const handleCreateTask = async (title: string, description?: string) => {
    try {
      await createTask({ title, description });
      setShowForm(false);
    } catch (err) {
      console.error('Failed to create task:', err);
    }
  };

  const handleToggleTask = async (id: string, completed: boolean) => {
    try {
      await toggleTaskCompletion(id, !completed);
    } catch (err) {
      console.error('Failed to toggle task:', err);
    }
  };

  if (loading) return <div className="text-center py-8">Loading tasks...</div>;

  return (
    <div className="max-w-3xl mx-auto p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">My Todo List</h1>
        <button
          onClick={() => setShowForm(!showForm)}
          className="bg-blue-500 hover:bg-blue-600 text-white py-2 px-4 rounded-lg transition-colors"
        >
          {showForm ? 'Cancel' : '+ Add Task'}
        </button>
      </div>

      {error && (
        <div className="mb-4 p-4 bg-red-100 text-red-700 rounded-lg">
          {error}
        </div>
      )}

      {showForm && (
        <div className="mb-6">
          <TodoForm onSubmit={handleCreateTask} onCancel={() => setShowForm(false)} />
        </div>
      )}

      {tasks.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-gray-500 text-lg">No tasks yet. Add a new task to get started!</p>
        </div>
      ) : (
        <div className="space-y-3">
          {tasks.map((task) => (
            <TodoItem
              key={task.id}
              task={task}
              onToggle={() => handleToggleTask(task.id, task.completed)}
              onDelete={() => deleteTask(task.id)}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default TodoList;