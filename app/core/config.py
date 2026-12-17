# Libs
from pydantic import model_validator  # Pydantic
from pydantic_settings import BaseSettings, SettingsConfigDict  # Pydantic Settings


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str | None = None

    # JWT Configs
    JWT_SECRET_KEY: str | None = None
    JWT_ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="forbid",
    )

    @model_validator(mode="after")
    def validate_database(self):
        if not self.DATABASE_URL:
            raise ValueError("DATABASE_URL is required.")

        if not self.JWT_SECRET_KEY:
            raise ValueError("JWT_SECRET_KEY is required.")

        if not self.JWT_ALGORITHM:
            raise ValueError("JWT_ALGORITHM is required.")

        return self


settings = Settings()
