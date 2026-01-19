'use client';

import { useEffect, useState } from 'react';
import TaskList from '../../components/tasks/TaskList';
import TaskForm from '../../components/tasks/TaskForm';
import { Task } from '../../hooks/useTasks';
import useTasks from '../../hooks/useTasks';

export default function TaskManager() {
  const { tasks, fetchTasks, createTask, updateTask, deleteTask, toggleTaskCompletion, loading, error } = useTasks();
  const [editingTask, setEditingTask] = useState<Task | null>(null);

  useEffect(() => {
    fetchTasks();
  }, [fetchTasks]);

  const handleCreateTask = async (taskData: { title: string; description?: string; completed?: boolean }) => {
    const result = await createTask(taskData);
    if (result.success) {
      setEditingTask(null);
    }
  };

  const handleUpdateTask = async (taskId: string, taskData: { title: string; description?: string; completed?: boolean }) => {
    const result = await updateTask(taskId, taskData);
    if (result.success) {
      setEditingTask(null);
    }
  };

  const handleEditClick = (task: Task) => {
    setEditingTask(task);
  };

  const handleCancelEdit = () => {
    setEditingTask(null);
  };

  const handleToggleCompletion = async (task: Task) => {
    const result = await toggleTaskCompletion(task.id, task.completed);
    if (!result.success) {
      console.error('Failed to update task completion:', result.error);
    }
  };

  return (
    <div className="space-y-6">
      <div className="bg-white shadow overflow-hidden sm:rounded-lg p-6">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Manage Your Tasks</h2>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4" role="alert">
            <span className="block sm:inline">{error}</span>
          </div>
        )}

        <TaskForm
          onSubmit={editingTask ? (data) => handleUpdateTask(editingTask.id, data) : handleCreateTask}
          onCancel={editingTask ? handleCancelEdit : undefined}
          initialData={editingTask || undefined}
          isSubmitting={loading}
        />

        <div className="mt-8">
          <TaskList
            tasks={tasks}
            onEdit={handleEditClick}
            onDelete={deleteTask}
            onToggleCompletion={handleToggleCompletion}
            loading={loading}
          />
        </div>
      </div>
    </div>
  );
}