# Correct commands to run the backend with auto-reload

## Development Mode (with auto-reload)
```bash
cd backend/src
python main.py
```

Or alternatively:
```bash
cd backend/src
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Production Mode (without auto-reload)
```bash
cd backend/src
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Additional useful commands:

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/

# Format code
black .

# Lint code
flake8 .