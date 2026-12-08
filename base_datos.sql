--1. Creacion de la base de datos Sistema de Gestion de Huertos Urbanos
CREATE DATABASE gestion_huertos;
USE gestion_huertos;

--1. Registrar huertos, parcelas y tipos de cultivos
--registro HUERTOS
CREATE TABLE huerto (
    id_huerto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    ubicacion VARCHAR(150) NOT NULL,
    superficie_total DECIMAL(10,2) NOT NULL
);

--regustro PARCELAS
CREATE TABLE parcela (
    id_parcela INT AUTO_INCREMENT PRIMARY KEY,
    id_huerto INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    superficie DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_huerto) REFERENCES huerto(id_huerto)
);

--registro CULTIVOS
CREATE TABLE cultivo (
    id_cultivo INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(200),
    temporada VARCHAR(50)
);

--2 Registrar las siembras realizadas, incluyendo fecha y cantidad
CREATE TABLE siembra (
    id_siembra INT AUTO_INCREMENT PRIMARY KEY,
    id_parcela INT NOT NULL,
    id_cultivo INT NOT NULL,
    id_persona INT,
    fecha_siembra DATE NOT NULL,
    cantidad INT NOT NULL,
    unidad VARCHAR(15) NOT NULL DEFAULT 'semillas',
    fecha_estimada_cosecha DATE,
    estado VARCHAR(15) NOT NULL DEFAULT 'pendiente'
);

INSERT INTO siembra 
(id_parcela, id_cultivo, id_persona, fecha_siembra, cantidad, unidad, fecha_estimada_cosecha, estado)
VALUES
(1, 1, 1, '2026-01-10', 500, 'semillas', '2026-04-10', 'pendiente'),
(2, 2, 2, '2026-01-15', 300, 'semillas', '2026-05-15', 'creciendo'),
(3, 3, 1, '2026-02-01', 200, 'plantas', '2026-06-01', 'creciendo'),
(4, 4, 3, '2026-02-10', 100, 'semillas', '2026-07-10', 'cosechado'),
(5, 5, 2, '2026-03-05', 400, 'semillas', '2026-08-05', 'pendiente');

SELECT * FROM siembra;

-- 3: Controlar el estado de los cultivos (sembrado, en crecimiento o cosechado)

-- Cuántos cultivos hay en cada estado
SELECT estado, COUNT(*) AS total 
FROM siembra 
GROUP BY estado;

-- Cultivos que siguen activos
SELECT * 
FROM v_estado_cultivos 
WHERE estado <> 'cosechado';

-- Cambiar el estado de una siembra 
UPDATE siembra 
SET estado = 'en_crecimiento' 
WHERE id_siembra = 11;

-- Ver el historial de cambios de esa siembra
SELECT * 
FROM historial_estado_siembra 
WHERE id_siembra = 11 
ORDER BY fecha_cambio;


-- 4. Registrar las cosechas y consultar el historial por parcela
CREATE TABLE IF NOT EXISTS cosecha (
    id_cosecha INT AUTO_INCREMENT PRIMARY KEY,
    id_parcela INT NOT NULL,
    id_siembra INT NULL,
    fecha_cosecha DATE NOT NULL,
    cantidad_cosechada DECIMAL(10,2) NOT NULL,
    observaciones VARCHAR(255) NULL,
    FOREIGN KEY (id_parcela) REFERENCES parcela(id_parcela),
    FOREIGN KEY (id_siembra) REFERENCES siembra(id_siembra)
);

-- Registrar cosechas de ejemplo (alineadas con id_parcela e id_siembra del Problema 2)
INSERT INTO cosecha (id_parcela, id_siembra, fecha_cosecha, cantidad_cosechada, observaciones)
VALUES
(1, 1, '2026-06-15', 45.00, 'Cosecha de prueba en parcela 1'),
(1, 2, '2026-07-01', 28.50, 'Segunda cosecha registrada en parcela 1'),
(2, 3, '2026-07-10', 92.00, 'Cosecha en parcela 2');

-- Consultar el historial de cosechas de una parcela específica (ej. parcela 1)
SELECT
    c.id_cosecha,
    p.nombre AS parcela,
    cu.nombre AS cultivo,
    s.fecha_siembra,
    c.fecha_cosecha,
    s.cantidad AS cantidad_sembrada,
    c.cantidad_cosechada,
    c.observaciones
FROM cosecha c
INNER JOIN parcela p ON c.id_parcela = p.id_parcela
LEFT JOIN siembra s ON c.id_siembra = s.id_siembra
LEFT JOIN cultivo cu ON s.id_cultivo = cu.id_cultivo
WHERE c.id_parcela = 1
ORDER BY c.fecha_cosecha DESC, c.id_cosecha DESC;


-- 5. Obtener reportes de producción agrícola por cultivo y periodo

-- Producción total por cultivo en un periodo (ej. de junio a septiembre de 2026)
SELECT
    cu.nombre                           AS cultivo,
    COUNT(c.id_cosecha)                 AS numero_cosechas,
    SUM(c.cantidad_cosechada)           AS total_cosechado
FROM cosecha c
INNER JOIN siembra s  ON c.id_siembra = s.id_siembra
INNER JOIN cultivo cu ON s.id_cultivo = cu.id_cultivo
WHERE c.fecha_cosecha BETWEEN '2026-06-01' AND '2026-09-30'
GROUP BY cu.id_cultivo, cu.nombre
ORDER BY total_cosechado DESC;

-- Producción de cada cultivo mes a mes
SELECT
    cu.nombre                             AS cultivo,
    DATE_FORMAT(c.fecha_cosecha, '%Y-%m') AS periodo,
    SUM(c.cantidad_cosechada)             AS total_cosechado
FROM cosecha c
INNER JOIN siembra s  ON c.id_siembra = s.id_siembra
INNER JOIN cultivo cu ON s.id_cultivo = cu.id_cultivo
GROUP BY cu.id_cultivo, cu.nombre, DATE_FORMAT(c.fecha_cosecha, '%Y-%m')
ORDER BY cu.nombre, periodo;
