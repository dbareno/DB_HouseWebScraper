from abc import ABC, abstractmethod


class HtmlFetcher(ABC):
    """Define el contrato para obtener el HTML renderizado de una URL.

    Separa la estrategia de red (petición HTTP simple o navegador headless)
    de la lógica de parseo propia de cada scraper concreto, permitiendo
    cambiar de estrategia por inyección de dependencias sin modificar scrapers.
    """

    @abstractmethod
    async def fetch(self, url: str) -> str:
        """Obtiene el contenido HTML de la URL indicada.

        Args:
            url: URL absoluta del producto a consultar.

        Returns:
            El HTML de la página como cadena de texto.

        Raises:
            Exception: Si la página no puede obtenerse; el scraper que invoca
                es responsable de envolver el fallo en un ScrapingError.
        """
