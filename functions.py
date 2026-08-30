from validations import validar_telefono

def client_ranking():
    '''Objetivo: Ordenar los registros de mayor a menor por precio acumulado y mostrar el ranking.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
     '''
    print()
    print("\n---CLASIFICACIÓN DE CLIENTES POR FACTURACIÓN---\n")
    print()

def calcular_precio_final(precio_base, contrato):
    """
    Objetivo: Retornar el precio modificado segun el tipo de contrato.
    """
    if contrato == "Trimestral":
        return precio_base * 0.90
    return precio_base

def registrarClientes(baseDeDatos):
    """
    Objetivo: Solicitar datos, calcular costo y agregar registro a la base de datos.
    """
    print("\n--- REGISTRO DE NUEVO SERVICIO ---")

    telefono = input("Telefono del cliente: ")
    while not validar_telefono(telefono):
        print("Formato invalido. Deben ser exactamente 10 numeros (Ej: 1145678901).")
        telefono = input("Telefono del cliente: ")

    barrio = input("Barrio: ").title()
    while barrio == "":
        print("El barrio no puede estar vacio.")
        barrio = input("Barrio: ").title()
    calle = input("Calle: ").title()
    while calle == "":
        print("La calle no puede estar vacia.")
        calle = input("Calle: ").title()
    dptos = int(input("Cantidad de departamentos a fumigar: "))
    while dptos <= 0:
        print("Ingrese un numero mayor a 0.")
        dptos = int(input("Cantidad de departamentos a fumigar: "))

    for i in range(dptos):
        print(f"--- Ingresando datos del Dpto {i+1} de {dptos} ---")
        piso = input("Piso: ").upper()
        while piso == "":
            print("El piso no puede estar vacio.")
            piso = input("Piso: ").upper()
        dpto = input("Departamento: ").upper()
        while dpto == "":
            print("El departamento no puede estar vacio.")
            dpto = input("Departamento: ").upper()
            
        print("Tipo de contrato:")
        print("  1 - Trimestral (10% de descuento)")
        print("  2 - Puntual")
        opcion_contrato = input("Seleccione una opción (1-2): ")
        while opcion_contrato != "1" and opcion_contrato != "2":
            print("Opción invalida. Ingrese 1 o 2.")
            opcion_contrato = input("Seleccione una opción (1-2): ")
        if opcion_contrato == "1":
            contrato = "Trimestral"
        else:
            contrato = "Puntual"

        precio_acumulado_depto = 0
        lista_tratamientos = []
        agregar_otro = "S"
        while agregar_otro == "S":
            print("Tipo de tratamiento:")
            print("  1 - Roedores   ($10.000/depto)")
            print("  2 - Cucarachas ($12.000/depto)")
            print("  3 - Hormigas   ($11.000/depto)")
            print("  4 - Generales  ($20.000/depto)")
            print("  5 - Todos      ($30.000/depto)")
            opcion_tratamiento = input("Seleccione una opción (1-5): ")
            while opcion_tratamiento not in ["1", "2", "3", "4", "5"]:
                print("Opcion invalida. Ingrese un numero del 1 al 5.")
                opcion_tratamiento = input("Seleccione una opcion (1-5): ")
                
            if opcion_tratamiento == "1":
                tratamiento = "Roedores"
                precio_base = 10000
            elif opcion_tratamiento == "2":
                tratamiento = "Cucarachas"
                precio_base = 12000
            elif opcion_tratamiento == "3":
                tratamiento = "Hormigas"
                precio_base = 11000
            elif opcion_tratamiento == "4":
                tratamiento = "Generales"
                precio_base = 20000
            elif opcion_tratamiento == "5":
                tratamiento = "Todos"
                precio_base = 30000

            precio_acumulado_depto += precio_base
            lista_tratamientos.append(tratamiento)

            if tratamiento == "Todos":
                agregar_otro = "N"
            else:
                agregar_otro = input("¿Desea agregar otro tratamiento a este depto? (S/N): ").upper()

        precio_final = calcular_precio_final(precio_acumulado_depto, contrato)

        cliente_premium = False
        if precio_final >= 25000:
            cliente_premium = True

        nuevo_registro = [telefono, barrio, calle, piso, dpto, contrato, lista_tratamientos, precio_final, cliente_premium]
        baseDeDatos.append(nuevo_registro)
        print(f"Registro exitoso. Total a cobrar a este depto: ${precio_final:,.0f}")
        if cliente_premium:
            print("*** ¡Servicio clasificado como Premium! ***")