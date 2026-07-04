from fastapi import FastAPI

from app.api.exception_handlers import register_exception_handlers
from app.api.routes.health import router as health_router


def create_app() -> FastAPI:
    """Crea y configura la instancia principal de la aplicación FastAPI.

    Returns:
        La aplicación configurada con rutas y manejadores globales.
    """
    application = FastAPI(title="House Price Watcher API", version="0.1.0")
    register_exception_handlers(application)
    application.include_router(health_router)
    return application


app = create_app()
