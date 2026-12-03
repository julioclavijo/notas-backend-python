import os
from urllib.parse import urlsplit

import pytest

# La prueba usa exclusivamente una base dedicada que termina en _test.
test_url = os.getenv('TEST_DATABASE_URL', '')
if not test_url:
    pytest.skip('Configure TEST_DATABASE_URL con una base PostgreSQL separada', allow_module_level=True)
if not test_url.startswith('postgresql+psycopg://') or not urlsplit(test_url).path.endswith('_test'):
    raise RuntimeError('TEST_DATABASE_URL debe ser PostgreSQL y terminar en una base *_test')
os.environ['DATABASE_URL'] = test_url

from fastapi.testclient import TestClient
from app.database import Base, engine
from app.main import app


def test_relacion_venta_resumen_y_errores():
    # Solo se tocan las tablas de la base dedicada *_test.
    Base.metadata.drop_all(engine)
    try:
        with TestClient(app) as client:
            a = client.post('/productos', json={'nombre': 'Teclado', 'precio': '50.00'})
            b = client.post('/productos', json={'nombre': 'Ratón', 'precio': '20.00'})
            assert a.status_code == b.status_code == 201
            pid = a.json()['id']
            assert client.post('/ventas', json={'producto_id': 999, 'cantidad': 1}).status_code == 404
            assert client.post('/ventas', json={'producto_id': pid, 'cantidad': 0}).status_code == 422
            v = client.post('/ventas', json={'producto_id': pid, 'cantidad': 2})
            assert v.status_code == 201 and v.json()['total'] == '100.00'
            assert len(client.get(f'/productos/{pid}/ventas').json()) == 1
            assert client.get('/productos/999/ventas').status_code == 404
            assert client.get('/ventas?producto_id=999').json() == []
            r = client.get('/reportes/resumen').json()
            assert [(x['nombre'], x['unidades_vendidas'], x['ingreso_total']) for x in r] == [
                ('Teclado', 2, '100.00'), ('Ratón', 0, '0.00')]
    finally:
        Base.metadata.drop_all(engine)
