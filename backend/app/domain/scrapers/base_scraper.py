from abc import ABC, abstractmethod
from typing import ClassVar

from app.domain.dtos.product_dto import ScrapedProductDTO, StoreName
from app.domain.exceptions.scraping_error import ScrapingError
from app.domain.scrapers.html_fetcher import HtmlFetcher


class BaseScraper(ABC):
    """Clase base abstracta para los scrapers de cada comercio.

    Aplica el patrón Template Method: el flujo de obtención del HTML es común
    a todos los comercios y cada subclase implementa únicamente el parseo.
    La estrategia de red se recibe por inyección de dependencias (HtmlFetcher),
    de modo que un mismo scraper puede operar sobre sitios estáticos o
    dinámicos sin cambiar su código.
    """

    store: ClassVar[StoreName]

    def __init__(self, fetcher: HtmlFetcher) -> None:
        """Inicializa el scraper con la estrategia de red inyectada.

        Args:
            fetcher: Implementación concreta encargada de obtener el HTML.
        """
        self._fetcher = fetcher

    async def scrape(self, url: str) -> ScrapedProductDTO:
        """Ejecuta el ciclo completo de scraping para una URL de producto.

        Args:
            url: URL absoluta del producto en el comercio.

        Returns:
            DTO inmutable con los datos extraídos del producto.

        Raises:
            ScrapingError: Si la obtención del HTML o el parseo fallan.
        """
        # Obtiene el HTML delegando la estrategia de red al fetcher inyectado.
        try:
            html = await self._fetcher.fetch(url)
        except ScrapingError:
            raise
        except Exception as exc:
            # Envuelve cualquier fallo técnico en la excepción de negocio.
            raise ScrapingError(url=url, store=self.store, reason=str(exc)) from exc
        # Delega el parseo del HTML a la implementación concreta del comercio.
        return self._parse(html, url)

    @abstractmethod
    def _parse(self, html: str, url: str) -> ScrapedProductDTO:
        """Extrae los datos del producto desde el HTML del comercio.

        Args:
            html: Contenido HTML de la página del producto.
            url: URL de origen del HTML, incluida en el DTO resultante.

        Returns:
            DTO inmutable con los datos extraídos del producto.

        Raises:
            ScrapingError: Si la estructura del HTML no permite la extracción.
        """
