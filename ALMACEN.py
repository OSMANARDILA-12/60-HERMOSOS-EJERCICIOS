
# EJERCICIO 7: CONTROLADOR DE INVENTARIO
# CON ALERTA DE REABASTECIMIENTO

print("       CONTROLADOR DE INVENTARIO")


# 1. Crear el diccionario de productos
inventario = {
    "P001": {
        "nombre": "Arroz",
        "existencia": 20,
        "minimo_requerido": 10,
        "costo_unitario": 3000
    },
    "P002": {
        "nombre": "Aceite",
        "existencia": 5,
        "minimo_requerido": 10,
        "costo_unitario": 8000
    },
    "P003": {
        "nombre": "Azucar",
        "existencia": 8,
        "minimo_requerido": 15,
        "costo_unitario": 4000
    },
    "P004": {
        "nombre": "Leche",
        "existencia": 25,
        "minimo_requerido": 10,
        "costo_unitario": 4500
    },
    "P005": {
        "nombre": "Cafe",
        "existencia": 3,
        "minimo_requerido": 12,
        "costo_unitario": 12000
    }
}


print("\nPRODUCTOS DEL INVENTARIO")

for codigo, producto in inventario.items():
    print(codigo, "-", producto["nombre"],
          "- Existencia:", producto["existencia"])

print("\n REGISTRAR VENTA ")

codigo_venta = input("Ingrese el codigo del producto: ")

if codigo_venta in inventario:

    unidades = int(input("Ingrese las unidades vendidas: "))

    if unidades <= 0:
        print("Error: Las unidades deben ser mayores que cero.")

    elif unidades <= inventario[codigo_venta]["existencia"]:

        inventario[codigo_venta]["existencia"] -= unidades

        print("Venta registrada correctamente.")
        print("Existencia actual:",
              inventario[codigo_venta]["existencia"])

    else:
        print("Error: No hay suficientes unidades disponibles.")

else:
    print("Error: El codigo del producto no existe.")


print("\n REPORTE DE REABASTECIMIENTO ")

total_reabastecimiento = 0
productos_alerta = 0

for codigo, producto in inventario.items():

    existencia = producto["existencia"]
    minimo = producto["minimo_requerido"]

    if existencia < minimo:

        faltantes = minimo - existencia

        costo = faltantes * producto["costo_unitario"]

        total_reabastecimiento += costo
        productos_alerta += 1

        print("\nCodigo:", codigo)
        print("Producto:", producto["nombre"])
        print("Existencia actual:", existencia)
        print("Minimo requerido:", minimo)
        print("Unidades por reabastecer:", faltantes)
        print("Costo de reabastecimiento: $", costo)


print("\n RESUMEN GENERAL ")

print("Productos que necesitan reabastecimiento:",
      productos_alerta)

print("Valor total de reabastecimiento: $",
      total_reabastecimiento)

if productos_alerta == 0:
    print("El inventario se encuentra en niveles adecuados.")

print("\nProceso finalizado.")

