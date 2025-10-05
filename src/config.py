from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Application configuration loaded from environment variables."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    model_name: str = Field(
        ...,
        description="The name of the model to use"
    )
    aws_bearer_token_bedrock: str = Field(
        ...,
        description="The AWS Bearer token for Bedrock"
    )
    aws_region: str = Field(
        ...,
        description="The AWS region to use"
    )
    aws_default_region: str = Field(
        default="us-east-1",
        description="The default AWS region to use if not specified"
    )


# Singleton instance
_config: Config | None = None


def get_config() -> Config:
    """Get the application configuration singleton.
    
    Returns:
        Config: The application configuration instance
    """
    global _config
    if _config is None:
        _config = Config()  # type: ignore[call-arg]

    print(_config.model_name)
    return _config

    