#!/usr/bin/env python3
"""
Database backup and recovery script for Todo Web Application.

This script provides functionality to:
- Create database backups
- Restore from backups
- List available backups
- Clean old backups
"""

import os
import sys
import argparse
import subprocess
import datetime
from pathlib import Path
import shutil


def get_db_url():
    """Get database URL from environment variables."""
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("Error: DATABASE_URL environment variable not set.")
        sys.exit(1)
    return db_url


def create_backup(backup_dir="backups"):
    """Create a database backup."""
    db_url = get_db_url()
    
    # Create backup directory if it doesn't exist
    backup_path = Path(backup_dir)
    backup_path.mkdir(exist_ok=True)
    
    # Generate backup filename with timestamp
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"todo_app_backup_{timestamp}.sql"
    backup_file_path = backup_path / backup_filename
    
    print(f"Creating backup: {backup_file_path}")
    
    try:
        # For PostgreSQL
        if "postgresql" in db_url or "postgres" in db_url:
            # Extract components from the database URL
            # Format: postgresql://user:password@host:port/database
            import re
            match = re.match(r'postgresql://([^:]+):([^@]+)@([^:]+):(\d+)/(.+)', db_url)
            if not match:
                print("Error: Could not parse PostgreSQL URL")
                sys.exit(1)
                
            user, password, host, port, database = match.groups()
            
            # Set the PGPASSWORD environment variable
            env = os.environ.copy()
            env['PGPASSWORD'] = password
            
            # Run pg_dump command
            cmd = [
                "pg_dump",
                "-h", host,
                "-p", port,
                "-U", user,
                "-d", database,
                "-f", str(backup_file_path)
            ]
            
            result = subprocess.run(cmd, env=env, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"Error creating backup: {result.stderr}")
                sys.exit(1)
                
        else:
            print(f"Unsupported database type in URL: {db_url}")
            sys.exit(1)
            
        print(f"Backup created successfully: {backup_file_path}")
        return str(backup_file_path)
        
    except Exception as e:
        print(f"Error creating backup: {str(e)}")
        sys.exit(1)


def list_backups(backup_dir="backups"):
    """List available backups."""
    backup_path = Path(backup_dir)
    if not backup_path.exists():
        print(f"Backup directory does not exist: {backup_path}")
        return
        
    backups = list(backup_path.glob("todo_app_backup_*.sql"))
    if not backups:
        print("No backups found.")
        return
        
    print("Available backups:")
    for backup in sorted(backups, key=lambda x: x.stat().st_mtime, reverse=True):
        mtime = datetime.datetime.fromtimestamp(backup.stat().st_mtime)
        print(f"  {backup.name} ({mtime})")


def restore_backup(backup_file, confirm=True):
    """Restore database from backup."""
    db_url = get_db_url()
    
    backup_path = Path(backup_file)
    if not backup_path.exists():
        print(f"Backup file does not exist: {backup_path}")
        sys.exit(1)
        
    if confirm:
        response = input(f"Are you sure you want to restore from {backup_file}? This will overwrite the current database. (yes/no): ")
        if response.lower() != "yes":
            print("Restore cancelled.")
            return
    
    print(f"Restoring from backup: {backup_file}")
    
    try:
        # For PostgreSQL
        if "postgresql" in db_url or "postgres" in db_url:
            # Extract components from the database URL
            import re
            match = re.match(r'postgresql://([^:]+):([^@]+)@([^:]+):(\d+)/(.+)', db_url)
            if not match:
                print("Error: Could not parse PostgreSQL URL")
                sys.exit(1)
                
            user, password, host, port, database = match.groups()
            
            # Set the PGPASSWORD environment variable
            env = os.environ.copy()
            env['PGPASSWORD'] = password
            
            # Run psql command to restore
            cmd = [
                "psql",
                "-h", host,
                "-p", port,
                "-U", user,
                "-d", database,
                "-f", str(backup_path)
            ]
            
            result = subprocess.run(cmd, env=env, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"Error restoring backup: {result.stderr}")
                sys.exit(1)
                
        else:
            print(f"Unsupported database type in URL: {db_url}")
            sys.exit(1)
            
        print("Restore completed successfully.")
        
    except Exception as e:
        print(f"Error during restore: {str(e)}")
        sys.exit(1)


def clean_old_backups(backup_dir="backups", days=30):
    """Remove backups older than specified days."""
    backup_path = Path(backup_dir)
    if not backup_path.exists():
        print(f"Backup directory does not exist: {backup_path}")
        return
        
    cutoff_time = datetime.datetime.now() - datetime.timedelta(days=days)
    backups = list(backup_path.glob("todo_app_backup_*.sql"))
    
    deleted_count = 0
    for backup in backups:
        mtime = datetime.datetime.fromtimestamp(backup.stat().st_mtime)
        if mtime < cutoff_time:
            print(f"Deleting old backup: {backup.name}")
            backup.unlink()
            deleted_count += 1
    
    print(f"Deleted {deleted_count} old backups.")


def main():
    parser = argparse.ArgumentParser(description="Database backup and recovery for Todo Web Application")
    parser.add_argument("action", choices=["create", "list", "restore", "clean"], 
                        help="Action to perform")
    parser.add_argument("--file", help="Backup file for restore action")
    parser.add_argument("--days", type=int, default=30, 
                        help="Number of days to keep backups (for clean action)")
    
    args = parser.parse_args()
    
    if args.action == "create":
        create_backup()
    elif args.action == "list":
        list_backups()
    elif args.action == "restore":
        if not args.file:
            print("Error: --file argument required for restore action")
            sys.exit(1)
        restore_backup(args.file)
    elif args.action == "clean":
        clean_old_backups(days=args.days)


if __name__ == "__main__":
    main()