'use client';

import React, { useState, useCallback } from 'react';
import { TextField, Button, FormControlLabel, Checkbox, Box, Typography } from '@mui/material';

interface TodoFormData {
  title: string;
  description?: string;
  is_completed: boolean;
}

interface TodoFormProps {
  initialData?: TodoFormData;
  onSubmit: (data: TodoFormData) => void;
  onCancel?: () => void;
  submitButtonText?: string;
}

const TodoForm: React.FC<TodoFormProps> = React.memo(({
  initialData = { title: '', description: '', is_completed: false },
  onSubmit,
  onCancel,
  submitButtonText = 'Submit'
}) => {
  const [formData, setFormData] = useState<TodoFormData>(initialData);

  const handleChange = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  }, []);

  const handleSubmit = useCallback((e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(formData);
  }, [onSubmit, formData]);

  return (
    <Box component="form" onSubmit={handleSubmit} sx={{ maxWidth: 600, mx: 'auto', p: 2 }}>
      <Typography variant="h6" gutterBottom>
        {initialData.title ? 'Edit Todo' : 'Create New Todo'}
      </Typography>

      <TextField
        fullWidth
        margin="normal"
        name="title"
        label="Title"
        value={formData.title}
        onChange={handleChange}
        required
        autoFocus
      />

      <TextField
        fullWidth
        margin="normal"
        name="description"
        label="Description"
        value={formData.description}
        onChange={handleChange}
        multiline
        rows={3}
      />

      <FormControlLabel
        control={
          <Checkbox
            name="is_completed"
            checked={formData.is_completed}
            onChange={handleChange}
          />
        }
        label="Completed"
      />

      <Box sx={{ mt: 2, display: 'flex', gap: 1 }}>
        <Button type="submit" variant="contained" color="primary">
          {submitButtonText}
        </Button>
        {onCancel && (
          <Button variant="outlined" onClick={onCancel}>
            Cancel
          </Button>
        )}
      </Box>
    </Box>
  );
});

export default TodoForm;