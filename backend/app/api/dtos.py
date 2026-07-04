from pydantic import BaseModel

from app.domain.dtos.product_dto import StoreName


class HealthDTO(BaseModel):
    """Representa la respuesta del endpoint de salud del servicio.

    Attributes:
        status: Estado actual del servicio.
    """

    status: str


class ErrorResponseDTO(BaseModel):
    """Representa la estructura estándar de error retornada por la API.

    Attributes:
        error: Código corto y estable del tipo de error.
        detail: Descripción legible de la causa del error.
        store: Comercio asociado al error, si aplica.
        url: URL asociada al error, si aplica.
    """

    error: str
    detail: str
    store: StoreName | None = None
    url: str | None = None
