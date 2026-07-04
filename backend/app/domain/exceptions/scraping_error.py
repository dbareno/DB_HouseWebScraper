from app.domain.dtos.product_dto import StoreName


class ScrapingError(Exception):
    """Excepción de negocio para fallos durante el proceso de scraping.

    Attributes:
        url: URL del producto cuya extracción falló.
        store: Comercio asociado al scraper que produjo el fallo.
        reason: Causa técnica del fallo.
    """

    def __init__(self, url: str, store: StoreName, reason: str) -> None:
        """Inicializa la excepción con el contexto completo del fallo.

        Args:
            url: URL del producto cuya extracción falló.
            store: Comercio asociado al scraper que produjo el fallo.
            reason: Causa técnica del fallo.
        """
        self.url = url
        self.store = store
        self.reason = reason
        super().__init__(f"Scraping failed for store '{store.value}' at '{url}': {reason}")
