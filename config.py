import os


class Settings:
    DB_PATH: str = os.getenv("TAX_DB_PATH", "tax_compliance.db")
    API_TITLE: str = "Assistente Jurídico Virtual - Compliance Tributário"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = (
        "API do assistente jurídico virtual para compliance tributário, "
        "capaz de processar consultas em linguagem natural, acessar "
        "jurisprudência e gerar recomendações personalizadas."
    )
    ALLOWED_ORIGINS: list = os.getenv(
        "TAX_ALLOWED_ORIGINS", "*"
    ).split(",")
    HOST: str = os.getenv("TAX_HOST", "0.0.0.0")
    PORT: int = int(os.getenv("TAX_PORT", "8000"))
    DEBUG: bool = os.getenv("TAX_DEBUG", "true").lower() == "true"


settings = Settings()
