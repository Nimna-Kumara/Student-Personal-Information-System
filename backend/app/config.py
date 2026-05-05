from pydantic import BaseSettings

class Settings(BaseSettings):
    ADMIN_USERNAME: str
    ADMIN_PASSWORD: str
    SECRET_KET: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    APP_NAME: str = "Student-Information-System"
    CORS_ORIGINS: list[str]

    class Config:
        env_file = ".env"

settings = Settings()

