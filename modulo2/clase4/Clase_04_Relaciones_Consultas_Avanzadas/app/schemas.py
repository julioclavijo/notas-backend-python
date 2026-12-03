from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class ProductoCrear(BaseModel):
    nombre: str = Field(min_length=1, max_length=100)
    precio: Decimal = Field(gt=0, max_digits=12, decimal_places=2)

class ProductoSalida(ProductoCrear):
    model_config = ConfigDict(from_attributes=True)
    id: int

class VentaCrear(BaseModel):
    producto_id: int = Field(gt=0)
    cantidad: int = Field(gt=0)

class VentaSalida(BaseModel):
    id: int
    producto_id: int
    producto_nombre: str
    cantidad: int
    precio_unitario: Decimal
    total: Decimal
    creada_en: datetime

class ResumenProducto(BaseModel):
    producto_id: int
    nombre: str
    unidades_vendidas: int
    ingreso_total: Decimal
