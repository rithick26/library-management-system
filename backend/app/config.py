from pydantic_settings import BaseSettings

from functools import lru_cache


class Settings(BaseSettings):
    # App Info
    PROJECT_NAME: str = "Library System API"
    VERSION: str = "1.0.0"

    # Database Configuration
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "library_db"
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "123456789"

    # Construct Database URL
    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    class Config:
        env_file = ".env"
        case_sensitive = True


# Cache settings (so it's loaded once)
@lru_cache()
def get_settings():
    return Settings()


# Create a global settings object
settings = get_settings()