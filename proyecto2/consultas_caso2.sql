-- 1. Cantidad de registros de cada tabla candidata
SELECT 'FactSales' AS Tabla, COUNT(*) AS Registros FROM FactSales
UNION ALL SELECT 'FactOnlineSales', COUNT(*) FROM FactOnlineSales
UNION ALL SELECT 'FactInventory', COUNT(*) FROM FactInventory;

-- 2. Llaves que tiene cada tabla de hechos (para decidir qué dimensiones comparten)
SELECT TABLE_NAME, COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME IN ('FactSales', 'FactOnlineSales', 'FactInventory')
  AND COLUMN_NAME LIKE '%Key'
ORDER BY COLUMN_NAME, TABLE_NAME;

-- 3. Validación: ventas y margen por clase de producto (deben coincidir con Power BI)
SELECT p.ClassName                                   AS Categoria,
       SUM(s.SalesAmount)                            AS Ventas,
       SUM(s.SalesAmount - s.TotalCost)              AS Margen,
       SUM(s.SalesAmount - s.TotalCost) * 1.0
         / SUM(s.SalesAmount)                        AS PorcentajeMargen
FROM FactSales AS s
JOIN DimProduct AS p ON s.ProductKey = p.ProductKey
GROUP BY p.ClassName
ORDER BY Ventas DESC;

-- 4. Tiendas por tipo (justifica el filtro de tiendas físicas)
SELECT StoreType, COUNT(*) AS Tiendas
FROM DimStore
GROUP BY StoreType;
