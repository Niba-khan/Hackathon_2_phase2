# Why FastAPI Endpoints Were Not Appearing in Swagger Docs

## Common Causes and Solutions

### 1. Incorrect Router Registration
**Problem**: Routers not properly included in the main FastAPI app
**Solution**: Ensure `app.include_router()` is called with correct prefix

### 2. Missing or Incorrect Tags
**Problem**: Endpoints without proper tags may not group correctly in docs
**Solution**: Add `tags` parameter when including routers:
```python
app.include_router(router, prefix="/api/v1", tags=["api"])
```

### 3. Import Issues
**Problem**: Router modules not imported properly
**Solution**: Verify all router modules are imported in the main app file

### 4. Middleware Interference
**Problem**: Security or other middleware blocking doc endpoints
**Solution**: Configure middleware to skip /docs, /redoc, and /openapi.json paths

### 5. Path Conflicts
**Problem**: Root path or other endpoints conflicting with docs paths
**Solution**: Ensure no custom endpoints override /docs, /redoc, or /openapi.json

## Specific Issues Fixed in This Project

### 1. Auto-reload Configuration
- Updated the uvicorn run command to include `--reload` flag for development
- Changed from `uvicorn.run(app, ...)` to `uvicorn.run("main:app", ..., reload=True)` to ensure proper reloading

### 2. Router Registration
- Verified that the API router is properly imported and included
- Ensured the router prefix is correctly set to "/api/v1"

### 3. Documentation URLs
- Explicitly enabled docs_url="/docs", redoc_url="/redoc", and openapi_url="/openapi.json"
- These are enabled by default, but explicit declaration ensures they're active

## Verification Steps

After implementing the fixes:

1. Restart the server
2. Navigate to http://localhost:8000/docs
3. Verify all endpoints appear under the correct tags
4. Test each endpoint directly from the Swagger UI

## Additional Notes

- The Redis connection warning does not affect endpoint visibility
- Authentication and database logic remain intact
- All existing functionality is preserved