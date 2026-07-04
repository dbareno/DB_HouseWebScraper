from datetime import datetime
from decimal import Decimal
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, computed_field


class StoreName(StrEnum):
    """Enumera los comercios soportados por el sistema de monitoreo de precios."""

    MERCADO_LIBRE = "mercado_libre"
    AMAZON = "amazon"
    HOMECENTER = "homecenter"
    KTRONIX = "ktronix"
    JUMBO = "jumbo"
    D1 = "d1"
    DOLLARCITY = "dollarcity"
    ARA = "ara"


class ProductCreateDTO(BaseModel):
    """Representa la entrada para registrar un producto a monitorear.

    Attributes:
        url: URL pública del producto en el comercio.
        store: Comercio al que pertenece la URL.
        alias: Nombre corto opcional definido por el usuario.
    """

    model_config = ConfigDict(str_strip_whitespace=True)

    url: HttpUrl
    store: StoreName
    alias: str | None = Field(default=None, max_length=120)


class ScrapedProductDTO(BaseModel):
    """Representa el resultado inmutable de una ejecución de scraping.

    Attributes:
        name: Nombre del producto según el comercio.
        url: URL del producto extraído.
        store: Comercio del cual se extrajo la información.
        price: Precio de venta actual del producto.
        list_price: Precio de lista original, si el comercio lo publica.
        currency: Código ISO 4217 de la moneda del precio.
        in_stock: Indica si el producto está disponible.
        scraped_at: Momento exacto de la extracción en UTC.
    """

    model_config = ConfigDict(frozen=True)

    name: str = Field(min_length=1)
    url: HttpUrl
    store: StoreName
    price: Decimal = Field(gt=0)
    list_price: Decimal | None = Field(default=None, gt=0)
    currency: str = Field(default="COP", min_length=3, max_length=3)
    in_stock: bool = True
    scraped_at: datetime

    @computed_field  # type: ignore[prop-decorator]
    @property
    def is_promotion(self) -> bool:
        """Indica si el precio actual está por debajo del precio de lista."""
        return self.list_price is not None and self.price < self.list_price


class ProductDTO(BaseModel):
    """Representa la salida pública de un producto monitoreado.

    Attributes:
        id: Identificador único del producto en el sistema.
        name: Nombre del producto según el comercio.
        url: URL pública del producto.
        store: Comercio al que pertenece el producto.
        current_price: Último precio conocido.
        currency: Código ISO 4217 de la moneda del precio.
        is_on_promotion: Indica si el último precio corresponde a una promoción.
        last_scraped_at: Fecha y hora de la última extracción exitosa.
    """

    id: str
    name: str
    url: HttpUrl
    store: StoreName
    current_price: Decimal
    currency: str
    is_on_promotion: bool
    last_scraped_at: datetime


class PricePointDTO(BaseModel):
    """Representa un punto individual dentro del historial de precios.

    Attributes:
        price: Precio de venta registrado en el punto.
        list_price: Precio de lista registrado, si existía.
        is_promotion: Indica si el punto correspondía a una promoción.
        scraped_at: Momento de la extracción del punto en UTC.
    """

    price: Decimal
    list_price: Decimal | None = None
    is_promotion: bool
    scraped_at: datetime


class PriceHistoryDTO(BaseModel):
    """Representa la serie histórica de precios de un producto.

    Attributes:
        product_id: Identificador del producto al que pertenece la serie.
        store: Comercio del producto.
        currency: Código ISO 4217 de la moneda de la serie.
        points: Lista ordenada cronológicamente de puntos de precio.
    """

    product_id: str
    store: StoreName
    currency: str
    points: list[PricePointDTO]
