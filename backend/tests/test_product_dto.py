from datetime import datetime, timezone
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.domain.dtos.product_dto import ScrapedProductDTO, StoreName

SCRAPED_AT: datetime = datetime(2026, 7, 3, 12, 0, 0, tzinfo=timezone.utc)


def test_is_promotion_true_when_price_below_list_price() -> None:
    """Verifica que un precio menor al de lista marca el producto en promoción."""
    # Arrange / Act: construye un DTO con descuento explícito.
    product = ScrapedProductDTO(
        name="Detergente líquido 3L",
        url="https://example.com/detergente-3l",
        store=StoreName.JUMBO,
        price=Decimal("18900"),
        list_price=Decimal("24900"),
        scraped_at=SCRAPED_AT,
    )

    # Assert: comprueba el cálculo del campo derivado.
    assert product.is_promotion is True


def test_is_promotion_false_without_list_price(
    scraped_product: ScrapedProductDTO,
) -> None:
    """Verifica que sin precio de lista el producto no se marca en promoción."""
    # Assert: el fixture no define list_price, por lo que no hay promoción.
    assert scraped_product.is_promotion is False


def test_scraped_product_rejects_non_positive_price() -> None:
    """Verifica que la validación rechaza precios menores o iguales a cero."""
    # Act / Assert: comprueba que Pydantic rechaza el precio inválido.
    with pytest.raises(ValidationError):
        ScrapedProductDTO(
            name="Producto inválido",
            url="https://example.com/invalido",
            store=StoreName.ARA,
            price=Decimal("0"),
            scraped_at=SCRAPED_AT,
        )
