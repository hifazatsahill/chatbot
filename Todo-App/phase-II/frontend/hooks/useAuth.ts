import { useState, useEffect } from 'react';
import { authAPI } from '../lib/api';
import { setAuthToken, removeAuthToken, isAuthenticated, getUserIdFromToken } from '../lib/auth';

interface User {
  id: string;
  email: string;
  created_at: string;
  updated_at: string;
}

interface AuthState {
  user: User | null;
  loading: boolean;
  error: string | null;
}

const useAuth = () => {
  const [authState, setAuthState] = useState<AuthState>({
    user: null,
    loading: true,
    error: null,
  });

  // Check authentication status on mount
  useEffect(() => {
    const checkAuthStatus = async () => {
      if (isAuthenticated()) {
        // Get user info from token or API
        const userId = getUserIdFromToken();
        if (userId) {
          // In a real app, you'd fetch user details from an API
          // For now, we'll just set a minimal user object
          setAuthState({
            user: { id: userId, email: '', created_at: '', updated_at: '' } as User,
            loading: false,
            error: null,
          });
        } else {
          setAuthState({ user: null, loading: false, error: null });
        }
      } else {
        setAuthState({ user: null, loading: false, error: null });
      }
    };

    checkAuthStatus();
  }, []);

  const login = async (email: string, password: string) => {
    setAuthState({ ...authState, loading: true, error: null });

    try {
      const response = await authAPI.login(email, password);
      const { access_token } = response.data;

      // Store token
      setAuthToken(access_token);

      // Update auth state
      const userId = getUserIdFromToken();
      if (userId) {
        setAuthState({
          user: { id: userId, email, created_at: '', updated_at: '' } as User,
          loading: false,
          error: null,
        });
      } else {
        throw new Error('Could not extract user ID from token');
      }

      return { success: true };
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Login failed';
      setAuthState({
        user: null,
        loading: false,
        error: errorMessage,
      });
      return { success: false, error: errorMessage };
    }
  };

  const register = async (email: string, password: string) => {
    setAuthState({ ...authState, loading: true, error: null });

    try {
      const response = await authAPI.register(email, password);
      const { access_token } = response.data;

      // Store token
      setAuthToken(access_token);

      // Update auth state
      const userId = getUserIdFromToken();
      if (userId) {
        setAuthState({
          user: { id: userId, email, created_at: '', updated_at: '' } as User,
          loading: false,
          error: null,
        });
      } else {
        throw new Error('Could not extract user ID from token');
      }

      return { success: true };
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Registration failed';
      setAuthState({
        user: null,
        loading: false,
        error: errorMessage,
      });
      return { success: false, error: errorMessage };
    }
  };

  const logout = async () => {
    try {
      await authAPI.logout();
    } catch (error) {
      console.error('Logout API call failed:', error);
    } finally {
      removeAuthToken();
      setAuthState({ user: null, loading: false, error: null });
    }
  };

  const clearError = () => {
    setAuthState({ ...authState, error: null });
  };

  return {
    ...authState,
    login,
    register,
    logout,
    clearError,
    isAuthenticated: !!authState.user,
  };
};

export default useAuth;