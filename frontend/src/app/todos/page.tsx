'use client';

import React, { useState, useEffect } from 'react';
import { 
  Container, 
  Typography, 
  Box, 
  Fab, 
  Dialog, 
  DialogTitle, 
  DialogContent,
  DialogActions,
  Button
} from '@mui/material';
import AddIcon from '@mui/icons-material/Add';
import TodoForm from '../../components/TodoForm';
import TodoList from '../../components/TodoList';
import { TodoTaskRead, TodoTaskCreate, TodoTaskUpdate } from '../../types/todo';
import { apiClient } from '../../services/apiClient';

const TodoPage = () => {
  const [todos, setTodos] = useState<TodoTaskRead[]>([]);
  const [loading, setLoading] = useState(true);
  const [openForm, setOpenForm] = useState(false);
  const [editingTodo, setEditingTodo] = useState<TodoTaskRead | null>(null);
  const [filter, setFilter] = useState<'all' | 'completed' | 'pending'>('all');

  // Fetch todos from API
  useEffect(() => {
    fetchTodos();
  }, [filter]);

  const fetchTodos = async () => {
    try {
      setLoading(true);
      const response = await apiClient.getTodos({ limit: 20, status: filter });
      setTodos(Array.isArray(response) ? response : []);
    } catch (error: any) {
      console.error('Failed to fetch todos:', error);
      // Show user-friendly error message
      alert(`Failed to load todos: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateTodo = async (todoData: TodoTaskCreate) => {
    try {
      setLoading(true);
      const response = await apiClient.createTodo(todoData);
      setTodos([response, ...todos]);
      setOpenForm(false);
    } catch (error: any) {
      console.error('Failed to create todo:', error);
      // Show user-friendly error message
      alert(`Failed to create todo: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleUpdateTodo = async (todoId: string, todoData: TodoTaskUpdate) => {
    try {
      setLoading(true);
      const response = await apiClient.updateTodo(todoId, todoData);
      setTodos(todos.map(todo => todo.id === todoId ? response : todo));
      setEditingTodo(null);
      setOpenForm(false);
    } catch (error: any) {
      console.error('Failed to update todo:', error);
      // Show user-friendly error message
      alert(`Failed to update todo: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleComplete = async (todo: TodoTaskRead) => {
    try {
      setLoading(true);
      const response = await apiClient.updateTodo(todo.id, { is_completed: !todo.is_completed });
      setTodos(todos.map(t => t.id === todo.id ? response : t));
    } catch (error: any) {
      console.error('Failed to update todo status:', error);
      // Show user-friendly error message
      alert(`Failed to update todo status: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteTodo = async (todoId: string) => {
    if (window.confirm('Are you sure you want to delete this todo?')) {
      try {
        setLoading(true);
        await apiClient.deleteTodo(todoId);
        setTodos(todos.filter(todo => todo.id !== todoId));
      } catch (error: any) {
        console.error('Failed to delete todo:', error);
        // Optionally show user-friendly error message
      } finally {
        setLoading(false);
      }
    }
  };

  const handleEditTodo = (todo: TodoTaskRead) => {
    setEditingTodo(todo);
    setOpenForm(true);
  };

  const handleOpenForm = () => {
    setEditingTodo(null);
    setOpenForm(true);
  };

  const handleCloseForm = () => {
    setOpenForm(false);
    setEditingTodo(null);
  };

  if (loading && todos.length === 0) { // Only show full loading screen if no todos exist yet
    return (
      <Container maxWidth="lg">
        <Box sx={{ textAlign: 'center', py: 4 }}>
          <Typography variant="h6">Loading todos...</Typography>
        </Box>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg">
      <Box sx={{ py: 4 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
          <Typography variant="h4" component="h1">
            My Todos
          </Typography>
          
          {/* Filter buttons */}
          <Box>
            <Button 
              variant={filter === 'all' ? 'contained' : 'outlined'} 
              onClick={() => setFilter('all')}
              sx={{ mr: 1 }}
            >
              All
            </Button>
            <Button 
              variant={filter === 'pending' ? 'contained' : 'outlined'} 
              onClick={() => setFilter('pending')}
              sx={{ mr: 1 }}
            >
              Pending
            </Button>
            <Button 
              variant={filter === 'completed' ? 'contained' : 'outlined'} 
              onClick={() => setFilter('completed')}
            >
              Completed
            </Button>
          </Box>
        </Box>

        <TodoList 
          todos={todos} 
          onToggleComplete={handleToggleComplete}
          onDelete={handleDeleteTodo}
          onEdit={handleEditTodo}
        />

        {/* Floating Action Button to add new todo */}
        <Fab 
          color="primary" 
          aria-label="add" 
          sx={{ position: 'fixed', bottom: 16, right: 16 }} 
          onClick={handleOpenForm}
        >
          <AddIcon />
        </Fab>

        {/* Dialog for adding/editing todos */}
        <Dialog open={openForm} onClose={handleCloseForm} maxWidth="sm" fullWidth>
          <DialogTitle>
            {editingTodo ? 'Edit Todo' : 'Create New Todo'}
          </DialogTitle>
          <DialogContent>
            <TodoForm
              initialData={editingTodo || undefined}
              onSubmit={(data) => {
                if (editingTodo) {
                  handleUpdateTodo(editingTodo.id, data);
                } else {
                  handleCreateTodo(data);
                }
              }}
              onCancel={handleCloseForm}
              submitButtonText={editingTodo ? 'Update' : 'Create'}
            />
          </DialogContent>
        </Dialog>
      </Box>
    </Container>
  );
};

export default TodoPage;