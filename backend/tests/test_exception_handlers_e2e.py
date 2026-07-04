import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

from app.api.exception_handlers import register_exception_handlers
from app.domain.dtos.product_dto import StoreName
from app.domain.exceptions.scraping_error import ScrapingError

FAILING_URL: str = "https://d1.com.co/producto/inexistente"


def _build_failing_app() -> FastAPI:
    """Construye una app mínima con una ruta que siempre lanza ScrapingError.

    Returns:
        Aplicación FastAPI con el manejador global registrado.
    """
    application = FastAPI()
    register_exception_handlers(application)

    @application.get("/simulate-failure")
    async def simulate_failure() -> None:
        raise ScrapingError(url=FAILING_URL, store=StoreName.D1, reason="element not found")

    return application


@pytest.mark.asyncio
async def test_scraping_error_returns_502_with_error_payload() -> None:
    """Verifica que ScrapingError se traduce en una respuesta HTTP 502 limpia."""
    # Arrange: monta un cliente ASGI real contra la app de prueba, sin sockets.
    app = _build_failing_app()
    transport = ASGITransport(app=app)

    # Act: realiza una petición real vía el stack HTTP completo de FastAPI.
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/simulate-failure")

    # Assert: comprueba el código de estado y el cuerpo de error estandarizado.
    assert response.status_code == 502
    body = response.json()
    assert body["error"] == "scraping_error"
    assert body["detail"] == "element not found"
    assert body["store"] == StoreName.D1.value
    assert body["url"] == FAILING_URL
