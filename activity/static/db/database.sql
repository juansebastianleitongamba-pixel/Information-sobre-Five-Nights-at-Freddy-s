CREATE DATABASE IF NOT EXISTS fnaf_db;
USE fnaf_db;

CREATE TABLE IF NOT EXISTS usuarios_registro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    numero VARCHAR(30) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    ciudad VARCHAR(100),
    pais VARCHAR(100),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Si la tabla ya existía con la columna edad, ejecuta también:
-- ALTER TABLE usuarios_registro ADD COLUMN fecha_nacimiento DATE NULL;
-- ALTER TABLE usuarios_registro MODIFY edad TINYINT UNSIGNED NULL;

