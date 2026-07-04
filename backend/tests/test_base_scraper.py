from unittest.mock import AsyncMock

import pytest

from app.domain.dtos.product_dto import ScrapedProductDTO, StoreName
from app.domain.exceptions.scraping_error import ScrapingError
from app.domain.scrapers.base_scraper import BaseScraper
from app.domain.scrapers.html_fetcher import HtmlFetcher

PRODUCT_URL: str = "https://example.com/arena-gatos-10kg"


class _StubScraper(BaseScraper):
    """Scraper mínimo que retorna un resultado fijo para las pruebas."""

    store = StoreName.D1

    def __init__(self, fetcher: HtmlFetcher, result: ScrapedProductDTO) -> None:
        """Inicializa el stub con el fetcher simulado y el resultado fijo.

        Args:
            fetcher: Fetcher simulado inyectado en la clase base.
            result: DTO que el método de parseo retorna siempre.
        """
        super().__init__(fetcher)
        self._result = result

    def _parse(self, html: str, url: str) -> ScrapedProductDTO:
        """Retorna el resultado fijo ignorando el HTML recibido.

        Args:
            html: Contenido HTML recibido, no utilizado por el stub.
            url: URL de origen, no utilizada por el stub.

        Returns:
            El DTO fijo configurado en el constructor.
        """
        return self._result


@pytest.mark.asyncio
async def test_scrape_returns_parsed_dto_when_fetch_succeeds(
    scraped_product: ScrapedProductDTO,
) -> None:
    """Verifica que el flujo completo retorna el DTO parseado."""
    # Arrange: prepara un fetcher simulado que retorna HTML válido.
    fetcher = AsyncMock(spec=HtmlFetcher)
    fetcher.fetch.return_value = "<html><body>producto</body></html>"
    scraper = _StubScraper(fetcher, scraped_product)

    # Act: ejecuta el ciclo de scraping sobre la URL de prueba.
    result = await scraper.scrape(PRODUCT_URL)

    # Assert: comprueba el DTO retornado y la invocación única del fetcher.
    assert result == scraped_product
    fetcher.fetch.assert_awaited_once_with(PRODUCT_URL)


@pytest.mark.asyncio
async def test_scrape_wraps_generic_failure_in_scraping_error(
    scraped_product: ScrapedProductDTO,
) -> None:
    """Verifica que un fallo técnico del fetcher se envuelve como ScrapingError."""
    # Arrange: simula un fallo de red genérico en el fetcher.
    fetcher = AsyncMock(spec=HtmlFetcher)
    fetcher.fetch.side_effect = TimeoutError("connection timed out")
    scraper = _StubScraper(fetcher, scraped_product)

    # Act / Assert: comprueba la conversión a la excepción de negocio.
    with pytest.raises(ScrapingError) as exc_info:
        await scraper.scrape(PRODUCT_URL)
    assert exc_info.value.store is StoreName.D1
    assert exc_info.value.url == PRODUCT_URL
    assert "connection timed out" in exc_info.value.reason


@pytest.mark.asyncio
async def test_scrape_propagates_existing_scraping_error(
    scraped_product: ScrapedProductDTO,
) -> None:
    """Verifica que un ScrapingError del fetcher se propaga sin re-envolver."""
    # Arrange: el fetcher lanza directamente la excepción de negocio.
    original = ScrapingError(url=PRODUCT_URL, store=StoreName.D1, reason="blocked")
    fetcher = AsyncMock(spec=HtmlFetcher)
    fetcher.fetch.side_effect = original
    scraper = _StubScraper(fetcher, scraped_product)

    # Act / Assert: comprueba que la excepción original llega intacta.
    with pytest.raises(ScrapingError) as exc_info:
        await scraper.scrape(PRODUCT_URL)
    assert exc_info.value is original
