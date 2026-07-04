from datetime import datetime, timezone
from decimal import Decimal

import pytest

from app.domain.dtos.product_dto import ScrapedProductDTO, StoreName


@pytest.fixture
def scraped_product() -> ScrapedProductDTO:
    """Provee un DTO de producto scrapeado válido y reutilizable en pruebas.

    Returns:
        DTO inmutable con datos representativos de un producto de D1.
    """
    return ScrapedProductDTO(
        name="Arena para gatos 10kg",
        url="https://example.com/arena-gatos-10kg",
        store=StoreName.D1,
        price=Decimal("25900"),
        currency="COP",
        scraped_at=datetime(2026, 7, 3, 12, 0, 0, tzinfo=timezone.utc),
    )
