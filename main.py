import logging

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from tax_compliance_assistant.config import settings
from tax_compliance_assistant.infrastructure.persistence.database import (
    initialize_database,
)
from tax_compliance_assistant.interface.api.routes import router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

logger = logging.getLogger("tax_assistant")


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.API_TITLE,
        version=settings.API_VERSION,
        description=settings.API_DESCRIPTION,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router)

    @app.get("/health")
    def health_check():
        return {"status": "ok", "service": "tax-compliance-assistant"}

    return app


app = create_app()


def main():
    logger.info("Inicializando banco de dados...")
    initialize_database()
    logger.info("Banco de dados inicializado com sucesso.")

    uvicorn.run(
        "tax_compliance_assistant.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )


if __name__ == "__main__":
    main()
