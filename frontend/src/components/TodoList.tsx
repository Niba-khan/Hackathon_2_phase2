'use client';

import React from 'react';
import { 
  List, 
  ListItem, 
  ListItemText, 
  ListItemSecondaryAction, 
  IconButton, 
  Checkbox, 
  Typography, 
  Box,
  Paper
} from '@mui/material';
import { Delete as DeleteIcon, Edit as EditIcon } from '@mui/icons-material';
import { TodoTaskRead } from '../types/todo';

interface TodoListProps {
  todos: TodoTaskRead[];
  onToggleComplete: (todo: TodoTaskRead) => void;
  onDelete: (todoId: string) => void;
  onEdit: (todo: TodoTaskRead) => void;
}

const TodoList: React.FC<TodoListProps> = React.memo(({
  todos,
  onToggleComplete,
  onDelete,
  onEdit
}) => {
  if (!todos || todos.length === 0) {
    return (
      <Paper elevation={3} sx={{ p: 2, mt: 2 }}>
        <Typography variant="body1" align="center" color="text.secondary">
          No todos found. Create your first todo!
        </Typography>
      </Paper>
    );
  }

  return (
    <Paper elevation={3} sx={{ mt: 2 }}>
      <List>
        {todos.map((todo) => (
          <ListItem 
            key={todo.id} 
            divider
            sx={{ 
              backgroundColor: todo.is_completed ? 'action.hover' : 'inherit',
              opacity: todo.is_completed ? 0.7 : 1
            }}
          >
            <Checkbox
              edge="start"
              checked={todo.is_completed}
              onChange={() => onToggleComplete(todo)}
              inputProps={{ 'aria-labelledby': `todo-${todo.id}-label` }}
            />
            <ListItemText
              id={`todo-${todo.id}-label`}
              primary={
                <Typography 
                  variant="body1" 
                  component="span"
                  sx={{
                    textDecoration: todo.is_completed ? 'line-through' : 'none'
                  }}
                >
                  {todo.title}
                </Typography>
              }
              secondary={
                todo.description && (
                  <Typography 
                    variant="body2" 
                    color="text.secondary"
                    sx={{
                      textDecoration: todo.is_completed ? 'line-through' : 'none'
                    }}
                  >
                    {todo.description}
                  </Typography>
                )
              }
            />
            <ListItemSecondaryAction>
              <IconButton 
                edge="end" 
                aria-label="edit" 
                onClick={() => onEdit(todo)}
              >
                <EditIcon />
              </IconButton>
              <IconButton 
                edge="end" 
                aria-label="delete" 
                onClick={() => onDelete(todo.id)}
              >
                <DeleteIcon />
              </IconButton>
            </ListItemSecondaryAction>
          </ListItem>
        ))}
      </List>
    </Paper>
  );
});

export default TodoList;