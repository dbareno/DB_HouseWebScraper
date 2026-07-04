import httpx

from app.domain.scrapers.html_fetcher import HtmlFetcher

# Encabezados que imitan un navegador real para reducir bloqueos básicos.
DEFAULT_HEADERS: dict[str, str] = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "es-CO,es;q=0.9",
}


class HttpxHtmlFetcher(HtmlFetcher):
    """Obtiene HTML de sitios estáticos mediante peticiones HTTP asíncronas.

    Adecuado para comercios que renderizan el precio en el servidor
    (por ejemplo MercadoLibre), donde no se requiere ejecutar JavaScript.
    """

    def __init__(self, timeout_seconds: float = 15.0) -> None:
        """Inicializa el fetcher con el tiempo máximo de espera.

        Args:
            timeout_seconds: Segundos máximos de espera por la respuesta.
        """
        self._timeout_seconds = timeout_seconds

    async def fetch(self, url: str) -> str:
        """Descarga el HTML de la URL usando un cliente httpx asíncrono.

        Args:
            url: URL absoluta del producto a consultar.

        Returns:
            El HTML de la página como cadena de texto.

        Raises:
            httpx.HTTPError: Si la petición falla o retorna un estado de error.
        """
        # Abre un cliente efímero por petición para evitar estado compartido.
        async with httpx.AsyncClient(
            headers=DEFAULT_HEADERS,
            timeout=self._timeout_seconds,
            follow_redirects=True,
        ) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.text
