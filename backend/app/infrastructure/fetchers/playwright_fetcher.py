from typing import Literal

from playwright.async_api import async_playwright

from app.domain.scrapers.html_fetcher import HtmlFetcher

WaitStrategy = Literal["load", "domcontentloaded", "networkidle"]


class PlaywrightHtmlFetcher(HtmlFetcher):
    """Obtiene HTML de sitios dinámicos renderizando JavaScript con Chromium.

    Adecuado para comercios construidos sobre SPAs o plataformas VTEX
    (por ejemplo Homecenter, Ktronix o Jumbo), donde el precio solo existe
    después de ejecutar JavaScript en el navegador.
    """

    def __init__(
        self,
        wait_until: WaitStrategy = "networkidle",
        timeout_ms: int = 30_000,
    ) -> None:
        """Inicializa el fetcher con la estrategia de espera del navegador.

        Args:
            wait_until: Evento de carga que determina cuándo capturar el HTML.
            timeout_ms: Milisegundos máximos de espera por la navegación.
        """
        self._wait_until: WaitStrategy = wait_until
        self._timeout_ms = timeout_ms

    async def fetch(self, url: str) -> str:
        """Renderiza la página en un navegador headless y retorna su HTML.

        Args:
            url: URL absoluta del producto a consultar.

        Returns:
            El HTML renderizado de la página como cadena de texto.

        Raises:
            playwright.async_api.Error: Si la navegación o el render fallan.
        """
        # Lanza un navegador efímero para aislar cada extracción.
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch(headless=True)
            try:
                page = await browser.new_page(locale="es-CO")
                await page.goto(url, wait_until=self._wait_until, timeout=self._timeout_ms)
                return await page.content()
            finally:
                await browser.close()
