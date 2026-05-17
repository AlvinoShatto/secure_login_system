"""
Database Module for Password Strength Analyzer
Handles SQLite database operations for password reuse prevention.
"""

import sqlite3
import os
import hashlib
from logger import app_logger

class PasswordDatabase:
    """
    Manages SQLite database operations for storing and checking hashed passwords.
    Prevents password reuse and maintains password history.
    """
    
    DB_FILE = "passwords.db"
    
    def __init__(self):
        """Initialize database connection and create tables if needed."""
        self.connection = None
        self.init_database()
    
    def init_database(self):
        """Initialize database and create tables."""
        try:
            self.connection = sqlite3.connect(self.DB_FILE)
            cursor = self.connection.cursor()
            
            # Create passwords table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS password_hashes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    password_hash TEXT UNIQUE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    username TEXT DEFAULT 'user'
                )
            ''')
            
            # Create logs table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS password_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT NOT NULL,
                    details TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            self.connection.commit()
            app_logger.info("Database initialized successfully")
        except sqlite3.Error as e:
            app_logger.error(f"Database initialization error: {e}")
            raise
    
    def hash_password(self, password):
        """
        Hash password using SHA-256.
        
        Args:
            password (str): Plain text password
            
        Returns:
            str: SHA-256 hashed password
        """
        return hashlib.sha256(password.encode('utf-8')).hexdigest()
    
    def is_password_reused(self, password):
        """
        Check if password has been used before.
        
        Args:
            password (str): Password to check
            
        Returns:
            bool: True if password exists, False otherwise
        """
        try:
            password_hash = self.hash_password(password)
            cursor = self.connection.cursor()
            cursor.execute('SELECT id FROM password_hashes WHERE password_hash = ?', (password_hash,))
            result = cursor.fetchone()
            
            is_reused = result is not None
            app_logger.info(f"Password reuse check: {'REUSED' if is_reused else 'NEW'}")
            return is_reused
        except sqlite3.Error as e:
            app_logger.error(f"Error checking password reuse: {e}")
            return False
    
    def save_password(self, password, username='user'):
        """
        Save hashed password to database.
        
        Args:
            password (str): Plain text password to hash and save
            username (str): Username associated with password
            
        Returns:
            bool: True if saved successfully, False if already exists
        """
        try:
            password_hash = self.hash_password(password)
            cursor = self.connection.cursor()
            cursor.execute(
                'INSERT INTO password_hashes (password_hash, username) VALUES (?, ?)',
                (password_hash, username)
            )
            self.connection.commit()
            app_logger.info(f"Password saved for user: {username}")
            self.log_event('password_saved', f"New password saved for {username}")
            return True
        except sqlite3.IntegrityError:
            app_logger.warning(f"Password already exists in database for user: {username}")
            self.log_event('password_reused', f"Reused password attempted for {username}")
            return False
        except sqlite3.Error as e:
            app_logger.error(f"Error saving password: {e}")
            return False
    
    def log_event(self, event_type, details):
        """
        Log an event to the database.
        
        Args:
            event_type (str): Type of event
            details (str): Event details
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute(
                'INSERT INTO password_logs (event_type, details) VALUES (?, ?)',
                (event_type, details)
            )
            self.connection.commit()
        except sqlite3.Error as e:
            app_logger.error(f"Error logging event: {e}")
    
    def get_password_history(self, limit=10):
        """
        Retrieve password history from database.
        
        Args:
            limit (int): Number of records to retrieve
            
        Returns:
            list: List of tuples containing password history
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute(
                'SELECT id, created_at, username FROM password_hashes ORDER BY created_at DESC LIMIT ?',
                (limit,)
            )
            return cursor.fetchall()
        except sqlite3.Error as e:
            app_logger.error(f"Error retrieving password history: {e}")
            return []
    
    def close(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            app_logger.info("Database connection closed")
    
    def __del__(self):
        """Destructor to ensure database connection is closed."""
        self.close()


# Global database instance
db = PasswordDatabase()
