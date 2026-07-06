from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    aws_access_key_id: str
    aws_secret_access_key: str
    aws_region: str = "us-east-1"
    ses_from_email: str
    ses_to_email: str = "verify.centennial@gmail.com"
    client_origins: str = "http://localhost:5173"

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.client_origins.split(",") if origin.strip()]


settings = Settings()
