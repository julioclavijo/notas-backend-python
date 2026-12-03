-- PostgreSQL 16: ejecutar tras levantar la aplicación y registrar productos y ventas.
-- Relación: productos.id (1) -> ventas.producto_id (N). Esta consulta muestra las ventas del producto cuyo ID es 1, incluyendo el nombre del producto y el total de cada venta.
SELECT v.id, p.nombre, v.cantidad, v.precio_unitario, v.cantidad * v.precio_unitario AS total
FROM ventas AS v
    JOIN productos AS p ON p.id = v.producto_id
WHERE
    p.id = 1
ORDER BY v.id;

-- LEFT JOIN conserva productos sin ventas.
-- Esta consulta genera un resumen por producto: muestra cuántas unidades se han vendido y cuánto dinero han producido sus ventas. También incluye los productos que todavía no tienen ventas, con valores de cero.

SELECT p.id, p.nombre, COALESCE(SUM(v.cantidad), 0) AS unidades, COALESCE(
        SUM(
            v.cantidad * v.precio_unitario
        ), 0
    ) AS ingresos
FROM productos AS p
    LEFT JOIN ventas AS v ON v.producto_id = p.id
GROUP BY
    p.id,
    p.nombre
ORDER BY p.id;

-- Inspeccionar integridad e índice creado por el modelo ORM.
-- Esta consulta permite comprobar qué llave foránea e índices existen realmente en PostgreSQL para ventas.

SELECT conname, pg_get_constraintdef(oid) AS definicion
FROM pg_constraint WHERE conrelid = 'ventas'::regclass AND contype = 'f';

SELECT indexname, indexdef
FROM pg_indexes
WHERE
    tablename = 'ventas';

-- Optimización: medir con EXPLAIN; sustituir 1 por el ID real.
-- Esta instrucción le pide a PostgreSQL que ejecute una consulta y muestre cómo la resolvió: si recorrió la tabla, si utilizó un índice, cuántas filas encontró y qué recursos empleó.

EXPLAIN (ANALYZE, BUFFERS)
SELECT id, producto_id, cantidad
FROM ventas
WHERE
    producto_id = 1;
-- Con pocas filas PostgreSQL puede usar Seq Scan aun existiendo el índice.