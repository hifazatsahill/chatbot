import { Task } from '../../../hooks/useTasks';

interface TaskCompletionToggleProps {
  task: Task;
  onToggle: () => void;
}

export default function TaskCompletionToggle({ task, onToggle }: TaskCompletionToggleProps) {
  return (
    <button
      onClick={onToggle}
      className={`relative inline-flex h-6 w-11 flex-shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 ${
        task.completed ? 'bg-green-600' : 'bg-gray-200'
      }`}
      role="switch"
      aria-checked={task.completed}
    >
      <span className="sr-only">Mark task as {task.completed ? 'incomplete' : 'complete'}</span>
      <span
        className={`pointer-events-none relative inline-block h-5 w-5 transform rounded-full bg-white shadow ring-0 transition duration-200 ease-in-out ${
          task.completed ? 'translate-x-5' : 'translate-x-0'
        }`}
      >
        <span
          className={`absolute inset-0 flex h-full w-full items-center justify-center transition-opacity ${
            task.completed ? 'opacity-100' : 'opacity-0'
          }`}
          aria-hidden="true"
        >
          ✓
        </span>
        <span
          className={`absolute inset-0 flex h-full w-full items-center justify-center transition-opacity ${
            task.completed ? 'opacity-0' : 'opacity-100'
          }`}
          aria-hidden="true"
        >
          ○
        </span>
      </span>
    </button>
  );
}