from datetime import datetime, timezone
from decimal import Decimal
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

def utc_now():
    return datetime.now(timezone.utc)

class Producto(Base):
    __tablename__ = 'productos'
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    precio: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    ventas: Mapped[list['Venta']] = relationship(back_populates='producto', passive_deletes=True)
    __table_args__ = (CheckConstraint('precio > 0', name='ck_producto_precio_positivo'),)

class Venta(Base):
    __tablename__ = 'ventas'
    id: Mapped[int] = mapped_column(primary_key=True)
    producto_id: Mapped[int] = mapped_column(ForeignKey('productos.id', ondelete='RESTRICT'), nullable=False)
    cantidad: Mapped[int] = mapped_column(Integer, nullable=False)
    precio_unitario: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    creada_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    producto: Mapped[Producto] = relationship(back_populates='ventas')
    __table_args__ = (
        CheckConstraint('cantidad > 0', name='ck_venta_cantidad_positiva'),
        CheckConstraint('precio_unitario > 0', name='ck_venta_precio_positivo'),
        Index('ix_ventas_producto_id', 'producto_id'),
    )
