-- La base de datos ya es creada automáticamente por MYSQL_DATABASE
-- Este script se ejecuta en esa base de datos

CREATE TABLE IF NOT EXISTS productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    cantidad INT,
    precio DECIMAL(10, 2)
);

INSERT INTO productos (nombre, cantidad, precio) VALUES
('Producto 1', 10, 10.0),
('Producto 2', 20, 20.0),
('Producto 3', 30, 30.0);