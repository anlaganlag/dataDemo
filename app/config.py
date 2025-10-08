from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Lean API Credentials
    lean_app_id: str
    lean_client_secret: str
    
    # Lean API URLs
    lean_api_base_url: str = "https://sandbox.leantech.me"
    lean_auth_url: str = "https://auth.sandbox.leantech.me"
    
    # Webhook
    webhook_url: str
    
    # Database
    database_url: str = "sqlite:///./lean_data.db"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings():
    return Settings()
