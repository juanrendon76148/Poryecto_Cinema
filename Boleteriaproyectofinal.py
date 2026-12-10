nombres_funciones = ["Aventura", "Comedia", "Misterio"]
precios_funciones = [16000, 14000, 18000]

puestos_aventura = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
puestos_comedia = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
puestos_misterio = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

compras_numero = []
compras_cliente = []
compras_funcion = []
compras_cantidad = []
 

numero_actual = 1
opcion_menu = ""

while opcion_menu != "7":
    print("BOLETERIA DE CINE")
    print("1. Mostrar funciones, precios y puestos disponibles")
    print("2. Registrar una compra")
    print("3. Consultar compras y buscar por cliente")
    print("4. Modificar nombre del cliente")
    print("5. Cancelar una compra")
    print("6. Resumen por funcion")
    print("7. Salir")
    opcion_menu = input("Ingrese una opcion (1-7): ")

    # Punto 1:

    if opcion_menu == "1":
        print("FUNCIONES EN CARTELERA")
        
        print("1. Funcion:", nombres_funciones[0], "- Precio: $", precios_funciones[0])
        aventura_dispo = []
        for i in range(12):
            if puestos_aventura[i] == 0:
                aventura_dispo.append(i + 1)
        print("   Puestos disponibles:", aventura_dispo)

        print("2. Funcion:", nombres_funciones[1], "- Precio: $", precios_funciones[1])
        comedia_dispo = []
        for i in range(12):
            if puestos_comedia[i] == 0:
                comedia_dispo.append(i + 1)
        print("   Puestos disponibles:", comedia_dispo)

        print("3. Funcion:", nombres_funciones[2], "- Precio: $", precios_funciones[2])
        misterio_dispo = []
        for i in range(12):
            if puestos_misterio[i] == 0:
                misterio_dispo.append(i + 1)
        print("   Puestos disponibles:", misterio_dispo)

    
    

    elif opcion_menu == "7":
        print("Programa finalizado. ¡Gracias por venir a nuestro cine!")

    else:
        print("Opcion incorrecta. Intente nuevamente.")