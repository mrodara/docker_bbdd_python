import mysql.connector
from mysql.connector import Error


DB_CONFIG = {
    "host": "localhost",
    "user": "test",
    "password": "test",
    "database": "inventario",
    "port": 3306,
}

def conectar_mysql(config):
    conn = None
    try:
        conn = mysql.connector.connect(**config)
        if conn.is_connected():
            print("Conectado a MySQL")
            return conn 
    except Error as e:
        print(f"❌ Error al conectar a MySQL. Revisa tu configuración: {e}")
        print("Asegúrate de que el servidor MySQL esté corriendo y los datos de 'DB_CONFIG' sean correctos.")
        return None
    
def insertar_producto(conn, cursor, nombre, cantidad, precio):
  """Inserta un unico registo en la tabla productos"""

  sql_insert = "INSERT INTO productos (nombre, cantidad, precio) VALUES (%s, %s, %s)"
  datos = (nombre, cantidad, precio)

  cursor.execute(sql_insert,datos)
  conn.commit()
  print(f"Registro del producto {nombre} insertado correctamente")

def insertar_multiples_productos(conn, cursor, lista_productos):
  """Inserta multiples registros a la vez."""
  sql_insert = "INSERT INTO productos (nombre, cantidad, precio) VALUES (%s, %s, %s)"

  cursor.executemany(sql_insert, lista_productos)
  conn.commit()
  print(f"{len(lista_productos)} registros insertados correctamente")
  
def modificar_precio(conn, cursor, nombre, nuevo_precio):
  """Actualiza el precio de un artículo que previamente buscamos por su nombre"""
  sql_update = "UPDATE productos SET precio = %s WHERE nombre = %s"

  cursor.execute(sql_update, (nuevo_precio, nombre))
  conn.commit()
  print(f"Precio de {nombre} actualizado a {nuevo_precio}")

def eliminar_producto(conn, cursor, id):

  sql_delete = "DELETE FROM productos WHERE id= %s"

  cursor.execute(sql_delete, (id,))
  conn.commit()
  print(f"Producto con id {id} eliminado de la tabla.")




# Prueba la conexión
my_connection = conectar_mysql(DB_CONFIG)

my_cursor = my_connection.cursor()

#insertar_producto(my_connection, my_cursor, 'Laptop Gamer', 3, 1800.00)
#
#lista_productos = [
#    ('Teclado Mecánico', 10, 75.50),
#    ('Monitor Curvo', 5, 350.00),
#    ('Ratón Gaming', 20, 45.99)
#]
#
#insertar_multiples_productos(my_connection, my_cursor, lista_productos)

eliminar_producto(my_connection, my_cursor, 6)
modificar_precio(my_connection, my_cursor, 'Teclado Mecánico', 50.65)

my_connection.close()

print("Conexión cerrada tras la comprobación")
