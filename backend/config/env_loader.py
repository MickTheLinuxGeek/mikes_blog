"""
Environment Variable Loader for Django Blog Application

This module provides utilities for loading and managing environment variables
across different environments (development, staging, production).
"""

import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional, Union


class EnvironmentLoader:
    """
    Utility class for loading environment variables with fallbacks and type conversion.
    """
    
    def __init__(self, env_file: Optional[str] = None):
        """
        Initialize the environment loader.
        
        Args:
            env_file: Optional path to a specific .env file to load
        """
        self.base_dir = Path(__file__).resolve().parent.parent.parent
        self.env_file = env_file
        self._load_env_file()
    
    def _load_env_file(self) -> None:
        """
        Load environment variables from .env file if it exists.
        """
        try:
            import python_dotenv
            
            if self.env_file:
                env_path = self.base_dir / self.env_file
            else:
                # Try to load environment-specific file first
                environment = os.getenv('ENVIRONMENT', 'development')
                env_path = self.base_dir / f'.env.{environment}'
                
                # Fallback to .env if environment-specific file doesn't exist
                if not env_path.exists():
                    env_path = self.base_dir / '.env'
            
            if env_path.exists():
                python_dotenv.load_dotenv(env_path)
                print(f"Loaded environment variables from: {env_path}")
            else:
                print(f"No .env file found at: {env_path}")
                
        except ImportError:
            print("python-dotenv not installed. Install with: pip install python-dotenv")
            print("Environment variables will be loaded from system environment only.")
    
    def get(self, key: str, default: Any = None, cast: type = str) -> Any:
        """
        Get an environment variable with optional type casting and default value.
        
        Args:
            key: Environment variable name
            default: Default value if variable is not found
            cast: Type to cast the value to (str, int, bool, float, list)
            
        Returns:
            The environment variable value cast to the specified type
        """
        value = os.getenv(key, default)
        
        if value is None:
            return default
        
        # Handle string values
        if cast == str:
            return str(value)
        
        # Handle boolean values
        elif cast == bool:
            return self._cast_bool(value)
        
        # Handle integer values
        elif cast == int:
            try:
                return int(value)
            except (ValueError, TypeError):
                return default
        
        # Handle float values
        elif cast == float:
            try:
                return float(value)
            except (ValueError, TypeError):
                return default
        
        # Handle list values (comma-separated)
        elif cast == list:
            if isinstance(value, str):
                return [item.strip() for item in value.split(',') if item.strip()]
            return value if isinstance(value, list) else [value]
        
        # Default to string
        return str(value)
    
    def _cast_bool(self, value: Union[str, bool, int]) -> bool:
        """
        Cast a value to boolean.
        
        Args:
            value: Value to cast to boolean
            
        Returns:
            Boolean value
        """
        if isinstance(value, bool):
            return value
        
        if isinstance(value, int):
            return bool(value)
        
        if isinstance(value, str):
            return value.lower() in ('true', '1', 'yes', 'on', 'enabled')
        
        return bool(value)
    
    def get_database_url(self) -> str:
        """
        Get the database URL, constructing it from individual components if needed.
        
        Returns:
            Database URL string
        """
        database_url = self.get('DATABASE_URL')
        
        if database_url:
            return database_url
        
        # Construct from individual components
        db_name = self.get('POSTGRES_DB', 'blog_db')
        db_user = self.get('POSTGRES_USER', 'blog_user')
        db_password = self.get('POSTGRES_PASSWORD', 'blog_password')
        db_host = self.get('POSTGRES_HOST', 'localhost')
        db_port = self.get('POSTGRES_PORT', '5432')
        
        return f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    
    def get_redis_url(self) -> str:
        """
        Get the Redis URL, constructing it from individual components if needed.
        
        Returns:
            Redis URL string
        """
        redis_url = self.get('REDIS_URL')
        
        if redis_url:
            return redis_url
        
        # Construct from individual components
        redis_host = self.get('REDIS_HOST', 'localhost')
        redis_port = self.get('REDIS_PORT', '6379')
        redis_db = self.get('REDIS_DB', '0')
        
        return f"redis://{redis_host}:{redis_port}/{redis_db}"
    
    def is_production(self) -> bool:
        """
        Check if the current environment is production.
        
        Returns:
            True if environment is production
        """
        return self.get('ENVIRONMENT', 'development').lower() == 'production'
    
    def is_development(self) -> bool:
        """
        Check if the current environment is development.
        
        Returns:
            True if environment is development
        """
        return self.get('ENVIRONMENT', 'development').lower() == 'development'
    
    def get_allowed_hosts(self) -> list:
        """
        Get the list of allowed hosts.
        
        Returns:
            List of allowed host strings
        """
        return self.get('ALLOWED_HOSTS', ['localhost', '127.0.0.1'], cast=list)
    
    def get_cors_origins(self) -> list:
        """
        Get the list of CORS allowed origins.
        
        Returns:
            List of CORS origin strings
        """
        return self.get('CORS_ALLOWED_ORIGINS', ['http://localhost:3000'], cast=list)


# Global instance for easy importing
env = EnvironmentLoader()


# Convenience functions for common operations
def get_env(key: str, default: Any = None, cast: type = str) -> Any:
    """Convenience function to get environment variable."""
    return env.get(key, default, cast)


def get_database_url() -> str:
    """Convenience function to get database URL."""
    return env.get_database_url()


def get_redis_url() -> str:
    """Convenience function to get Redis URL."""
    return env.get_redis_url()


def is_production() -> bool:
    """Convenience function to check if in production."""
    return env.is_production()


def is_development() -> bool:
    """Convenience function to check if in development."""
    return env.is_development()