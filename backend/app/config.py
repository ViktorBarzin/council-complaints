from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    app_secret_key: str = "change-me"
    app_public_url: str = "http://localhost:8000"
    app_upload_dir: str = "/tmp/council-complaints-uploads"
    database_url: str = "postgresql+asyncpg://council_complaints:council_complaints@postgres:5432/council_complaints"
    smtp_host: str = "mail.example.com"
    smtp_port: int = 587
    smtp_username: str = "mailer"
    smtp_password: str = "change-me"
    smtp_from: str = "noreply@example.com"


settings = Settings()
