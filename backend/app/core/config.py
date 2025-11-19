from pydantic import BaseSettings


class Settings(BaseSettings):
    ENV: str = "development"
    APP_NAME: str = "uae-legal-automation-chatbot"

    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    DATABASE_URL: str | None = None
    SQLITE_URL: str | None = "sqlite:///./legal_chatbot.db"

    # Integrations
    PINECONE_API_KEY: str | None = None
    PINECONE_ENV: str | None = None
    PINECONE_INDEX: str | None = None

    AWS_ACCESS_KEY_ID: str | None = None
    AWS_SECRET_ACCESS_KEY: str | None = None
    AWS_REGION: str | None = None
    S3_BUCKET_NAME: str | None = None

    ZOHO_CLIENT_ID: str | None = None
    ZOHO_CLIENT_SECRET: str | None = None
    ZOHO_REFRESH_TOKEN: str | None = None
    ZOHO_BASE_URL: str | None = "https://www.zohoapis.com/crm/v2"

    WHATSAPP_TOKEN: str | None = None
    TELEGRAM_BOT_TOKEN: str | None = None

    LANGCHAIN_API_KEY: str | None = None
    HUGGINGFACEHUB_API_TOKEN: str | None = None

    # RAG / Legal docs
    LEGAL_DOCS_DIR: str = "backend/legal_docs"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()