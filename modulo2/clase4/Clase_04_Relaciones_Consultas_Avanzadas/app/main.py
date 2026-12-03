from contextlib import asynccontextmanager
from decimal import Decimal
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from .database import Base, engine, get_db
from .models import Producto, Venta
from .schemas import ProductoCrear, ProductoSalida, VentaCrear, VentaSalida, ResumenProducto

@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(engine)  # Solo laboratorio; en producción se usan migraciones.
    yield

app = FastAPI(title='Clase 4 · Productos y Ventas', lifespan=lifespan)

def salida_venta(venta: Venta) -> VentaSalida:
    return VentaSalida(
        id=venta.id, producto_id=venta.producto_id,
        producto_nombre=venta.producto.nombre, cantidad=venta.cantidad,
        precio_unitario=venta.precio_unitario,
        total=venta.precio_unitario * venta.cantidad, creada_en=venta.creada_en,
    )

@app.post('/productos', response_model=ProductoSalida, status_code=201)
def crear_producto(data: ProductoCrear, db: Session = Depends(get_db)):
    producto = Producto(nombre=data.nombre.strip(), precio=data.precio)
    if not producto.nombre:
        raise HTTPException(422, 'El nombre no puede estar vacío')
    db.add(producto)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, 'Ya existe un producto con ese nombre')
    db.refresh(producto)
    return producto

@app.get('/productos', response_model=list[ProductoSalida])
def listar_productos(db: Session = Depends(get_db)):
    return db.scalars(select(Producto).order_by(Producto.id)).all()

@app.post('/ventas', response_model=VentaSalida, status_code=201)
def crear_venta(data: VentaCrear, db: Session = Depends(get_db)):
    producto = db.get(Producto, data.producto_id)
    if producto is None:
        raise HTTPException(404, 'Producto no encontrado')
    venta = Venta(producto_id=producto.id, cantidad=data.cantidad, precio_unitario=producto.precio)
    db.add(venta)
    db.commit()
    db.refresh(venta)
    venta.producto = producto
    return salida_venta(venta)

@app.get('/ventas', response_model=list[VentaSalida])
def listar_ventas(producto_id: int | None = Query(None, gt=0), db: Session = Depends(get_db)):
    consulta = select(Venta).options(joinedload(Venta.producto)).order_by(Venta.id)
    if producto_id is not None:
        consulta = consulta.where(Venta.producto_id == producto_id)
    return [salida_venta(v) for v in db.scalars(consulta).all()]

@app.get('/productos/{producto_id}/ventas', response_model=list[VentaSalida])
def ventas_del_producto(producto_id: int, db: Session = Depends(get_db)):
    if db.get(Producto, producto_id) is None:
        raise HTTPException(404, 'Producto no encontrado')
    consulta = (select(Venta).options(joinedload(Venta.producto))
                .where(Venta.producto_id == producto_id).order_by(Venta.id))
    return [salida_venta(v) for v in db.scalars(consulta).all()]

@app.get('/reportes/resumen', response_model=list[ResumenProducto])
def resumen(db: Session = Depends(get_db)):
    # LEFT JOIN conserva productos sin ventas; COALESCE transforma NULL en cero.
    consulta = (select(Producto.id, Producto.nombre,
                       func.coalesce(func.sum(Venta.cantidad), 0).label('unidades'),
                       func.coalesce(func.sum(Venta.cantidad * Venta.precio_unitario), 0).label('ingresos'))
                .outerjoin(Venta, Venta.producto_id == Producto.id)
                .group_by(Producto.id, Producto.nombre).order_by(Producto.id))
    return [ResumenProducto(producto_id=r.id, nombre=r.nombre,
                            unidades_vendidas=r.unidades,
                            ingreso_total=Decimal(r.ingresos)) for r in db.execute(consulta)]
