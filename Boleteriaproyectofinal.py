nombres_funciones = ["Aventura", "Comedia", "Misterio"]
precios_funciones = [16000, 14000, 18000]

puestos_aventura = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
puestos_comedia = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
puestos_misterio = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

compras_numero = []
compras_cliente = []
compras_funcion = []
compras_cantidad = []
compras_puestos = []
compras_cargo = []
compras_subtotal = []
compras_descuento = []
compras_total = []
compras_estado = []  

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

    # Punto 2:

    elif opcion_menu == "2":
        print("REGISTRAR COMPRA")
        cliente = input("Ingrese el nombre del cliente: ")
        while cliente == "":
            print("No atendemos gente que no tenga nombre.")
            cliente = input("Ingrese el nombre del cliente: ")

        print("Seleccione la funcion:")
        print("1. Aventura ($16000)")
        print("2. Comedia ($14000)")
        print("3. Misterio ($18000)")
        op_func = input("Opcion (1-3): ")

        while op_func != "1" and op_func != "2" and op_func != "3":
            print("Opcion invalida.")
            op_func = input("Opcion (1-3): ")

        if op_func == "1":
            nombre_func = "Aventura"
            precio_base = 16000
            lista_puestos_func = puestos_aventura
        elif op_func == "2":
            nombre_func = "Comedia"
            precio_base = 14000
            lista_puestos_func = puestos_comedia
        else:
            nombre_func = "Misterio"
            precio_base = 18000
            lista_puestos_func = puestos_misterio

        cantidad_libres = 0
        puestos_libres_mostrar = []
        for i in range(12):
            if lista_puestos_func[i] == 0:
                cantidad_libres = cantidad_libres + 1
                puestos_libres_mostrar.append(i + 1)

        if cantidad_libres == 0:
            print("No hay puestos disponibles para esta funcion.")
        else:
            print("Puestos disponibles:", puestos_libres_mostrar)
            cantidad = int(input("¿Cuantas entradas desea comprar?: "))
            while cantidad < 1 or cantidad > cantidad_libres:
                print("Cantidad invalida. Debe ser entre 1 y", cantidad_libres)
                cantidad = int(input("¿Cuantas entradas desea comprar?: "))

            puestos_elegidos = []
            contador_puestos = 0
            while contador_puestos < cantidad:
                puesto = int(input("Ingrese el numero de puesto (1-12): "))
                if puesto < 1 or puesto > 12:
                    print("Error: El puesto debe estar entre 1 y 12.")
                elif lista_puestos_func[puesto - 1] == 1:
                    print("Error: Ese puesto ya esta ocupado.")
                else:
                    lista_puestos_func[puesto - 1] = 1
                    puestos_elegidos.append(puesto)
                    contador_puestos = contador_puestos + 1

            cargo = float(input("Ingrese el cargo adicional por entrada (puede ser 0): "))
            while cargo < 0:
                print("El cargo no puede ser negativo.")
                cargo = float(input("Ingrese el cargo adicional por entrada (puede ser 0): "))

            subtotal = (precio_base + cargo) * cantidad
            if cantidad >= 4:
                descuento = subtotal * 0.15
            else:
                descuento = 0.0
            total = subtotal - descuento

            compras_numero.append(numero_actual)
            compras_cliente.append(cliente)
            compras_funcion.append(nombre_func)
            compras_cantidad.append(cantidad)
            compras_puestos.append(puestos_elegidos)
            compras_cargo.append(cargo)
            compras_subtotal.append(subtotal)
            compras_descuento.append(descuento)
            compras_total.append(total)
            compras_estado.append("Activa")

            print("Compra hecha Awo")
            print("Numero de compra:", numero_actual)
            print("Cliente:", cliente)
            print("Funcion:", nombre_func)
            print("Cantidad:", cantidad)
            print("Puestos:", puestos_elegidos)
            print("Cargo adicional por entrada: $", cargo)
            print("Subtotal: $", subtotal)
            print("Descuento (15%): $", descuento)
            print("Total a pagar: $", total)

            numero_actual = numero_actual + 1


     # Punto 3: 

    elif opcion_menu == "3":
        print(" Registros de compras")
        if len(compras_numero) == 0:
            print("No hay compras registradas.")
        else:
            print("1. Mostrar todas las compras")
            print("2. Buscar por nombre de cliente")
            sub_op = input("Seleccione una opcion: ")

            if sub_op == "1":
                for i in range(len(compras_numero)):
                    print("----------------------------------------")
                    print("Compra #:", compras_numero[i], "| Estado:", compras_estado[i])
                    print("Cliente:", compras_cliente[i], "| Funcion:", compras_funcion[i])
                    print("Cantidad:", compras_cantidad[i], "| Puestos:", compras_puestos[i])
                    print("Cargo c/u: $", compras_cargo[i], "| Subtotal: $", compras_subtotal[i])
                    print("Descuento: $", compras_descuento[i], "| Total: $", compras_total[i])

            elif sub_op == "2":
                nombre_buscar = input("Ingrese el nombre del cliente a buscar: ").lower()
                encontrado = False
                for i in range(len(compras_numero)):
                    if nombre_buscar in compras_cliente[i].lower():
                        encontrado = True
                        print("----------------------------------------")
                        print("Compra #:", compras_numero[i], "| Estado:", compras_estado[i])
                        print("Cliente:", compras_cliente[i], "| Funcion:", compras_funcion[i])
                        print("Cantidad:", compras_cantidad[i], "| Puestos:", compras_puestos[i])
                        print("Total: $", compras_total[i])
                if encontrado == False:
                    print("No se encontraron compras con ese nombre.")
            else:
                print("Opcion invalida.")

    # Punto 4

    elif opcion_menu == "4":
        print("Cambiar nombre del cliente.")
        if len(compras_numero) == 0:
            print("No hay compras registradas.")
        else:
            num_buscar = int(input("Ingrese el numero de compra: "))
            posicion = -1
            for i in range(len(compras_numero)):
                if compras_numero[i] == num_buscar:
                    posicion = i

            if posicion == -1:
                print("No existe una compra con ese numero.")
            else:
                print("Informacion de la compra antes del cambio:")
                print("Compra #:", compras_numero[posicion])
                print("Cliente actual:", compras_cliente[posicion])
                print("Funcion:", compras_funcion[posicion], "| Puestos:", compras_puestos[posicion])

                nuevo_nombre = input("\nIngrese el nuevo nombre del cliente: ")
                while nuevo_nombre == "":
                    print("No atendemos gente que no tenga nombre.")
                    nuevo_nombre = input("Ingrese el nuevo nombre del cliente: ")

                compras_cliente[posicion] = nuevo_nombre

                print("Informacion de la compra despues del cambio:")
                print("Compra #:", compras_numero[posicion])
                print("Cliente nuevo:", compras_cliente[posicion])
                print("Funcion:", compras_funcion[posicion], "| Puestos:", compras_puestos[posicion])

         # Punto 5

    elif opcion_menu == "5":
        print("Cancelar la compra.")
        if len(compras_numero) == 0:
            print("No hay compras registradas.")
        else:
            num_cancelar = int(input("Ingrese el numero de compra a cancelar: "))
            posicion = -1
            for i in range(len(compras_numero)):
                if compras_numero[i] == num_cancelar:
                    posicion = i

            if posicion == -1:
                print("No se encontro ese numero de compra.")
            elif compras_estado[posicion] == "Cancelada":
                print("Esta compra ya estaba cancelada.")
            else:
                print("Informacion de la compra antes de cancelar:")
                print("Compra #:", compras_numero[posicion], "| Estado:", compras_estado[posicion])
                print("Cliente:", compras_cliente[posicion], "| Funcion:", compras_funcion[posicion])
                print("Puestos ocupados por esta compra:", compras_puestos[posicion])

                func = compras_funcion[posicion]
                puestos_cancelados = compras_puestos[posicion]

                for p in puestos_cancelados:
                    if func == "Aventura":
                        puestos_aventura[p - 1] = 0
                    elif func == "Comedia":
                        puestos_comedia[p - 1] = 0
                    elif func == "Misterio":
                        puestos_misterio[p - 1] = 0

                compras_estado[posicion] = "Cancelada"

                print("Informacion de la cancelacion:")
                print("Compra #:", compras_numero[posicion], "| Estado:", compras_estado[posicion])
                print("Cliente:", compras_cliente[posicion], "| Funcion:", compras_funcion[posicion])
                print("Los puestos", puestos_cancelados, "han sido cancelados.")

    # Punto 6
   
    elif opcion_menu == "6":
        print("Resumen de cada funcion:")
        
        for f in range(3):
            nombre_f = nombres_funciones[f]
            entradas_vigentes = 0
            puestos_libres = 0
            recaudo_vigente = 0.0

            if nombre_f == "Aventura":
                lista_p = puestos_aventura
            elif nombre_f == "Comedia":
                lista_p = puestos_comedia
            else:
                lista_p = puestos_misterio

            for i in range(12):
                if lista_p[i] == 1:
                    entradas_vigentes = entradas_vigentes + 1
                else:
                    puestos_libres = puestos_libres + 1

            for j in range(len(compras_numero)):
                if compras_funcion[j] == nombre_f and compras_estado[j] == "Activa":
                    recaudo_vigente = recaudo_vigente + compras_total[j]

            print("Funcion:", nombre_f)
            print("  Entradas vigentes:", entradas_vigentes)
            print("  Puestos libres:", puestos_libres)
            print("  Recaudo vigente: $", recaudo_vigente)

    elif opcion_menu == "7":
        print("Programa finalizado. ¡Gracias por venir a nuestro cine!")

    else:
        print("Opcion incorrecta. No intente mas ya cerramos >:v")