# PROGRAMA MENU DE UN RESTAURANTE

import mysql.connector
from mysql.connector import Error

# Conexión a MySQL (Base de datos: menu)
try:
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456789",
        database="MENU"
    )
    cursor = conexion.cursor()
except Error as e:
    print(f" ❌ Error al conectar a la base de datos  menu: ")
    exit()

# Muestra un mensaje de bienvenida
print("📋 Bienvenido al Sistema de Gestión de menu")

# Bucle principal del sistema
while True:
    print("Seleccione una opción de menu:")
    print("1. Agregar un plato🍽️🍔")
    print("2. Eliminar un plato🍽️")
    print("3. Mostrar inventario de plato🍔")
    print("4. Salir👋")

    # Solicita la opción del usuario
    opcion = input("📋Ingrese el número de la opción deseada: ").strip()

    # Agregar platillo
    if opcion == "1":
        platillo = input("🍽️Ingrese el nombre del platillo a agregar: ").strip()

        if platillo:
            # Prepara la instrucción SQL para insertar en la tabla menu

            sql = "INSERT INTO platillo (nombre) VALUES (%s)"
            valores = (platillo,)
            cursor.execute(sql, valores)
            conexion.commit()

            print(f" platillo '{platillo }' agregado al inventario.\n")
        else:
            print(" No puede agregar un platillo con el nombre vacío.\n")

    # Eliminar un platillo
    elif opcion == "2":
        platillo = input("❌ Ingrese el nombre del platillo a eliminar: ").strip()

        if platillo:
            # Prepara la instrucción SQL para eliminar por nombre
            sql = "DELETE FROM platillo WHERE nombre = %s"
            valores = (platillo,)
            cursor.execute(sql, valores)
            conexion.commit()

            # Verifica si se eliminó al menos un registro
            if cursor.rowcount > 0:
                print(f" platillo '{platillo}' eliminado del inventario.\n")
            else:
                print(f"El platillo '{platillo}' no se encuentra en el inventario.\n")
        else:
            print(" Debe ingresar un nombre válido para eliminar.\n")

    # Mostrar Inventario
    elif opcion == "3":
        # Ejecuta la consulta para obtener todos los platillo
        cursor.execute("SELECT id, nombre FROM platillos")
        inventario = cursor.fetchall()

        # Verifica si no hay platillo registrados
        if len(inventario) == 0:
            print("El inventario está vacío. No hay platillo registrados.\n")
        else:
            print("\n📋 Inventario de platillo:")
            # Recorre uno por uno los platillos obtenidos
            for item in inventario:
                # item[0] es el ID, item[1] es el nombre
                print(f"ID: {item[0]} | Producto: {item[1]}")
            print()


    #  Salir
    elif opcion == "4":
        print(" 👋Gracias por usar el sistema de menu de restaurante vuelva pronto.")
        break

    else:
        print(" ❌Opción inválida. Ingrese un número del 1 al 4.\n")

# Cierra los recursos de manera limpia
cursor.close()
conexion.close()
