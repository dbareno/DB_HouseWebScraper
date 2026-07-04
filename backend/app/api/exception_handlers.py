from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.api.dtos import ErrorResponseDTO
from app.domain.exceptions.scraping_error import ScrapingError


def register_exception_handlers(app: FastAPI) -> None:
    """Registra los manejadores globales de excepciones de negocio.

    Centraliza la conversión de excepciones de dominio en respuestas HTTP
    limpias, evitando bloques try-except repetitivos en la lógica interna.

    Args:
        app: Instancia de FastAPI sobre la que se registran los manejadores.
    """

    @app.exception_handler(ScrapingError)
    async def handle_scraping_error(_: Request, exc: ScrapingError) -> JSONResponse:
        """Transforma un ScrapingError en una respuesta HTTP 502 controlada.

        Args:
            _: Petición entrante, no utilizada por el manejador.
            exc: Excepción de scraping capturada globalmente.

        Returns:
            Respuesta JSON con la estructura estándar de error de la API.
        """
        payload = ErrorResponseDTO(
            error="scraping_error",
            detail=exc.reason,
            store=exc.store,
            url=exc.url,
        )
        return JSONResponse(
            status_code=status.HTTP_502_BAD_GATEWAY,
            content=payload.model_dump(mode="json"),
        )
