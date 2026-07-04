from fastapi import APIRouter

from app.api.dtos import HealthDTO

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthDTO)
async def get_health() -> HealthDTO:
    """Retorna el estado de salud del servicio para orquestadores y monitoreo.

    Returns:
        DTO con el estado actual del servicio.
    """
    return HealthDTO(status="ok")
