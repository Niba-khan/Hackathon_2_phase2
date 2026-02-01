"""
Migration script to add optimized indexes to existing tables.
This script should be run after updating the model definitions.
"""
from sqlmodel import SQLModel, Session
from database import engine
from sqlalchemy import text


def create_indexes():
    """Create all necessary indexes for optimized performance."""
    print("Creating optimized indexes...")
    
    with Session(engine) as session:
        # Indexes for users table
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_users_is_active ON users (is_active);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_users_email_verified ON users (email_verified);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_users_created_at ON users (created_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_users_created_at_active ON users (created_at, is_active);"))
        
        # Indexes for todo_tasks table
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_todo_tasks_user_id ON todo_tasks (user_id);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_todo_tasks_is_completed ON todo_tasks (is_completed);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_todo_tasks_created_at ON todo_tasks (created_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_todo_tasks_updated_at ON todo_tasks (updated_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_todo_tasks_user_completed ON todo_tasks (user_id, is_completed);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_todo_tasks_user_created ON todo_tasks (user_id, created_at DESC);"))
        
        # Indexes for jwt_tokens table
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_user_id ON jwt_tokens (user_id);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_expires_at ON jwt_tokens (expires_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_is_revoked ON jwt_tokens (is_revoked);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_token_type ON jwt_tokens (token_type);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_created_at ON jwt_tokens (created_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_user_revoked ON jwt_tokens (user_id, is_revoked);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_jwt_tokens_expires_revoked ON jwt_tokens (expires_at, is_revoked);"))
        
        # Indexes for authentication_sessions table
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_user_id ON authentication_sessions (user_id);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_jwt_token_hash ON authentication_sessions (jwt_token_hash);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_created_at ON authentication_sessions (created_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_last_accessed_at ON authentication_sessions (last_accessed_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_expires_at ON authentication_sessions (expires_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_is_active ON authentication_sessions (is_active);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_ip_address ON authentication_sessions (ip_address);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_user_active ON authentication_sessions (user_id, is_active);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_token_active ON authentication_sessions (jwt_token_hash, is_active);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_auth_sessions_expires_active ON authentication_sessions (expires_at, is_active);"))
        
        # Indexes for user_tasks table
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_owner_user_id ON user_tasks (owner_user_id);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_is_completed ON user_tasks (is_completed);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_created_at ON user_tasks (created_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_updated_at ON user_tasks (updated_at);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_title ON user_tasks (title);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_owner_completed ON user_tasks (owner_user_id, is_completed);"))
        session.execute(text("CREATE INDEX IF NOT EXISTS idx_user_tasks_owner_created ON user_tasks (owner_user_id, created_at DESC);"))
        
        session.commit()
        print("All optimized indexes created successfully!")


def drop_indexes():
    """Drop the indexes if needed (for rollback purposes)."""
    print("Dropping indexes...")
    
    with Session(engine) as session:
        # Drop indexes for users table
        session.execute(text("DROP INDEX IF EXISTS idx_users_is_active;"))
        session.execute(text("DROP INDEX IF EXISTS idx_users_email_verified;"))
        session.execute(text("DROP INDEX IF EXISTS idx_users_created_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_users_created_at_active;"))
        
        # Drop indexes for todo_tasks table
        session.execute(text("DROP INDEX IF EXISTS idx_todo_tasks_user_id;"))
        session.execute(text("DROP INDEX IF EXISTS idx_todo_tasks_is_completed;"))
        session.execute(text("DROP INDEX IF EXISTS idx_todo_tasks_created_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_todo_tasks_updated_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_todo_tasks_user_completed;"))
        session.execute(text("DROP INDEX IF EXISTS idx_todo_tasks_user_created;"))
        
        # Drop indexes for jwt_tokens table
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_user_id;"))
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_expires_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_is_revoked;"))
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_token_type;"))
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_created_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_user_revoked;"))
        session.execute(text("DROP INDEX IF EXISTS idx_jwt_tokens_expires_revoked;"))
        
        # Drop indexes for authentication_sessions table
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_user_id;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_jwt_token_hash;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_created_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_last_accessed_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_expires_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_is_active;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_ip_address;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_user_active;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_token_active;"))
        session.execute(text("DROP INDEX IF EXISTS idx_auth_sessions_expires_active;"))
        
        # Drop indexes for user_tasks table
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_owner_user_id;"))
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_is_completed;"))
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_created_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_updated_at;"))
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_title;"))
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_owner_completed;"))
        session.execute(text("DROP INDEX IF EXISTS idx_user_tasks_owner_created;"))
        
        session.commit()
        print("Indexes dropped successfully!")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "drop":
        drop_indexes()
    else:
        create_indexes()