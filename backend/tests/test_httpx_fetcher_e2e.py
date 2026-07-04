import pytest

from app.infrastructure.fetchers.httpx_fetcher import HttpxHtmlFetcher

# Prueba de integración real contra un servicio HTTP público y estable.
HTTPBIN_HTML_URL: str = "https://httpbin.org/html"


@pytest.mark.asyncio
@pytest.mark.integration
async def test_httpx_fetcher_retrieves_real_html() -> None:
    """Verifica que el fetcher obtiene HTML real de un servidor externo."""
    # Arrange: instancia el fetcher con la estrategia HTTP real, sin mocks.
    fetcher = HttpxHtmlFetcher(timeout_seconds=10.0)

    # Act: realiza la petición contra un endpoint HTML público conocido.
    html = await fetcher.fetch(HTTPBIN_HTML_URL)

    # Assert: comprueba que el contenido corresponde a HTML válido.
    assert "<html>" in html.lower()


@pytest.mark.asyncio
@pytest.mark.integration
async def test_httpx_fetcher_raises_on_404() -> None:
    """Verifica que un estado HTTP de error se propaga como excepción."""
    # Arrange: instancia el fetcher apuntando a una ruta inexistente.
    fetcher = HttpxHtmlFetcher(timeout_seconds=10.0)

    # Act / Assert: comprueba que httpx lanza al recibir un 404.
    with pytest.raises(Exception):
        await fetcher.fetch("https://httpbin.org/status/404")
