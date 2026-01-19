import { useState, useEffect } from 'react';
import { taskAPI } from '../lib/api';
import { getUserIdFromToken } from '../lib/auth';

interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
}

interface TasksState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
}

const useTasks = () => {
  const [tasksState, setTasksState] = useState<TasksState>({
    tasks: [],
    loading: false,
    error: null,
  });

  const userId = getUserIdFromToken();

  const fetchTasks = async () => {
    if (!userId) {
      setTasksState(prev => ({ ...prev, error: 'User not authenticated' }));
      return;
    }

    setTasksState({ ...tasksState, loading: true, error: null });

    try {
      const response = await taskAPI.getTasks(userId);
      setTasksState({
        tasks: response.data,
        loading: false,
        error: null,
      });
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to fetch tasks';
      setTasksState({
        tasks: [],
        loading: false,
        error: errorMessage,
      });
    }
  };

  const createTask = async (taskData: { title: string; description?: string; completed?: boolean }) => {
    if (!userId) {
      setTasksState(prev => ({ ...prev, error: 'User not authenticated' }));
      return;
    }

    setTasksState({ ...tasksState, loading: true, error: null });

    try {
      const response = await taskAPI.createTask(userId, taskData);
      setTasksState(prev => ({
        ...prev,
        tasks: [...prev.tasks, response.data],
        loading: false,
      }));
      return { success: true };
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to create task';
      setTasksState(prev => ({
        ...prev,
        loading: false,
        error: errorMessage,
      }));
      return { success: false, error: errorMessage };
    }
  };

  const updateTask = async (taskId: string, taskData: { title?: string; description?: string; completed?: boolean }) => {
    if (!userId) {
      setTasksState(prev => ({ ...prev, error: 'User not authenticated' }));
      return;
    }

    setTasksState({ ...tasksState, loading: true, error: null });

    try {
      const response = await taskAPI.updateTask(userId, taskId, taskData);
      setTasksState(prev => ({
        ...prev,
        tasks: prev.tasks.map(task => task.id === taskId ? response.data : task),
        loading: false,
      }));
      return { success: true };
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to update task';
      setTasksState(prev => ({
        ...prev,
        loading: false,
        error: errorMessage,
      }));
      return { success: false, error: errorMessage };
    }
  };

  const deleteTask = async (taskId: string) => {
    if (!userId) {
      setTasksState(prev => ({ ...prev, error: 'User not authenticated' }));
      return;
    }

    setTasksState({ ...tasksState, loading: true, error: null });

    try {
      await taskAPI.deleteTask(userId, taskId);
      setTasksState(prev => ({
        ...prev,
        tasks: prev.tasks.filter(task => task.id !== taskId),
        loading: false,
      }));
      return { success: true };
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to delete task';
      setTasksState(prev => ({
        ...prev,
        loading: false,
        error: errorMessage,
      }));
      return { success: false, error: errorMessage };
    }
  };

  const toggleTaskCompletion = async (taskId: string, completed: boolean) => {
    if (!userId) {
      setTasksState(prev => ({ ...prev, error: 'User not authenticated' }));
      return;
    }

    setTasksState({ ...tasksState, loading: true, error: null });

    try {
      const response = await taskAPI.updateTaskCompletion(userId, taskId, !completed);
      setTasksState(prev => ({
        ...prev,
        tasks: prev.tasks.map(task =>
          task.id === taskId ? response.data : task
        ),
        loading: false,
      }));
      return { success: true };
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to update task completion';
      setTasksState(prev => ({
        ...prev,
        loading: false,
        error: errorMessage,
      }));
      return { success: false, error: errorMessage };
    }
  };

  const clearError = () => {
    setTasksState({ ...tasksState, error: null });
  };

  return {
    ...tasksState,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion,
    clearError,
  };
};

export default useTasks;