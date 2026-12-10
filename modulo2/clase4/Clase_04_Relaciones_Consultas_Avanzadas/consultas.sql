-- datos de productos
INSERT INTO productos (nombre,precio)
VALUES
    ('C4-Teclado', 60.00),
    ('C4-ratén', 20.00),
    ('C4-Monitor', 806.00),
    ('C4-Cable USB', 12.00),
    ('C4-Audifonos', 90.00),
    ('C4-Webcam', 150.00);

-- datos de ventas
INSERT INTO ventas (producto_id, cantidad, precio_unitario, creada_en)
SELECT p.id, datos.cantidad, datos.precio_unitario, datos.creada_en
FROM (
    VALUES
    ('C4-Teclado', 2, 50.00, TIMESTAMPTZ '2026-11-10 09:00:00-05'),
    ('C4-Teclado', 1, 50.00, TIMESTAMPTZ '2026-11-12 09:00:00-05'),
    ('C4-Teclado', 3, 60.00, TIMESTAMPTZ '2026-11-20 09:00:00-05'),
    ('C4-Monitor', 1, 800.00, TIMESTAMPTZ '2026-11-11 09:00:00-05'),
    ('C4-Monitor', 2, 800.00, TIMESTAMPTZ '2026-11-22 09:00:00-05'),
    ('C4-Cable USB', 5, 12.00, TIMESTAMPTZ '2026-11-15 09:00:00-05'),
    ('C4-Cable USB', 2, 12.00, TIMESTAMPTZ '2026-11-25 09:00:00-05'),
    ('C4-Cable USB', 1, 12.06, TIMESTAMPTZ '2026-11-18 09:00:00-05'),
    ('C4-Audifonos', 1, 96.00, TIMESTAMPTZ '2026-11-27 09:00:00-05')
) AS datos(nombre, cantidad, precio_unitario, creada_en)
JOIN productos AS p ON p.nombre = datos.nombre;

-- Total de ventas
SELECT * FROM ventas;

-- Total de productos
SELECT * FROM productos;

-- Mostrar productos por id
SELECT id, nombre, precio FROM productos ORDER BY id;

-- Mostrar productos por id
SELECT id, producto_id, cantidad, precio_unitario FROM ventas ORDER BY id;

-- Con uso de JOIN para conectar una consulta
SELECT v.id AS venta_id, p.nombre, v.cantidad, v.precio_unitario, v.cantidad * v.precio_unitario AS total 
FROM ventas AS v
JOIN productos AS p ON p.id = v.producto_id
WHERE p.id = 1
ORDER BY v.id;

-- validacion de los constrains
INSERT INTO ventas(producto_id, cantidad, precio_unitario, creada_en)
VALUES (999999, 1, 50.00, NOW());
-- Error: 
-- inserción o actualización en la tabla «ventas» viola la llave foránea «ventas_producto_id_fkey»
-- DETAIL: La llave (producto_id)=(999999) no está presente en la tabla «productos».

-- Consulta de error
SELECT conname, pg_get_constraintdef(oid) AS definicion
FROM pg_constraint
WHERE conrelid = 'ventas'::regclass() AND contype = 'f';

-- Consulta taller:
SELECT conname, pg_get_constraintdef(oid) AS definicion
FROM pg_constraint
WHERE conrelid = 'ventas'::regclass AND contype = 'f';