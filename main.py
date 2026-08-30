
menu_range = lambda valor, min_range, max_range: min_range <= valor <= max_range

def buscar_cliente(baseDeDatos):
    """
    Objetivo: Buscar un cliente por calle/piso/dpto, por barrio o por monto exacto, con opción de agregar servicios.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """
    if len(baseDeDatos) == 0:
        print("No hay registros en el sistema.")
        return

    while True:
        print("\n--- BUSCAR CLIENTE ---")
        print("1. Buscar por Calle, Piso y Dpto (Permite agregar servicios)")
        print("2. Buscar por Barrio")
        print("3. Buscar por Monto exacto")
        print("0. Volver al menú principal")
        
        opcion = input("Seleccione una opción (0-3): ")
        
        while not (opcion.isdigit() and menu_range(int(opcion), 0, 3)):
            print("Opción inválida. Ingresá 0, 1, 2 o 3.")
            opcion = input("Seleccione una opción (0-3): ")

        opcion = int(opcion)

        if opcion == 0:
            break
            
        elif opcion == 1:
            calle_buscada = input("Calle: ").title()
            piso_buscado = input("Piso: ").upper()
            dpto_buscado = input("Departamento: ").upper()
            
            encontrado = False

            for cliente in baseDeDatos:
                if cliente[1] == calle_buscada and cliente[2] == piso_buscado and cliente[3] == dpto_buscado:
                    encontrado = True
                    print(f"\nCliente: {cliente[1]} | Piso: {cliente[2]} | Dpto: {cliente[3]}")
                    print(f"Tratamientos actuales: {cliente[5]}")
                    print(f"Total a cobrar: ${cliente[6]}")

                    agregar = input("\n¿Desea agregar un nuevo servicio? (S/N): ").upper()
                    while agregar != "S" and agregar != "N":
                        print("Opción inválida. Ingresá S o N.")
                        agregar = input("¿Desea agregar otro tratamiento a este depto? (S/N): ").upper()
                        
                    if agregar == "S":
                        print("Tipo de tratamiento:")
                        print("  1 - Roedores   ($10.000/depto)")
                        print("  2 - Cucarachas ($12.000/depto)")
                        print("  3 - Hormigas   ($11.000/depto)")
                        print("  4 - Generales  ($20.000/depto)")
                        print("  5 - Todos      ($30.000/depto)")
                        
                        opcion_tratamiento = input("Seleccione una opción (1-5): ")
                        
                        
                        while not (opcion_tratamiento.isdigit() and menu_range(int(opcion_tratamiento), 1, 5)):
                            print("Opción inválida. Ingresá un número del 1 al 5.")
                            opcion_tratamiento = input("Seleccione una opción (1-5): ")
                            
                        opcion_tratamiento = int(opcion_tratamiento)

                        if opcion_tratamiento == 1:
                            tratamiento = "Roedores"
                            precio_base = 10000
                        elif opcion_tratamiento == 2:
                            tratamiento = "Cucarachas"
                            precio_base = 12000
                        elif opcion_tratamiento == 3:
                            tratamiento = "Hormigas"
                            precio_base = 11000
                        elif opcion_tratamiento == 4:
                            tratamiento = "Generales"
                            precio_base = 20000
                        elif opcion_tratamiento == 5:
                            tratamiento = "Todos"
                            precio_base = 30000

                        if cliente[4] == "Trimestral":
                            precio_base = precio_base * 0.90

                        cliente[5].append(tratamiento)
                        cliente[6] += precio_base

                        if cliente[6] >= 25000:
                            cliente[7] = True
                            print("*** ¡Por este monto el cliente ahora es Premium! ***")

                        print(f"\n¡Servicio agregado! Nuevo total a cobrar: ${cliente[6]}")
                    break

            if not encontrado:
                print("No se encontró ningún cliente con esa dirección.")

        elif opcion == 2:
            barrio_buscado = input("Ingrese el Barrio a buscar: ").title()
            print("\nResultados:")
            
            resultados_barrio = list(filter(lambda cliente: cliente[0] == barrio_buscado, baseDeDatos))

            if len(resultados_barrio) > 0:
                for cliente in resultados_barrio:
                    print(f"- Calle: {cliente[1]} | Piso: {cliente[2]} | Dpto: {cliente[3]} | Total: ${cliente[6]}")
            else:
                print("No se encontraron clientes en ese barrio.")

        elif opcion == 3:
            monto_buscado = float(input("Ingrese el monto a buscar: $"))
            print("\nResultados:")
            
            resultados_monto = list(filter(lambda cliente: int(cliente[6]) == int(monto_buscado), baseDeDatos))

            if len(resultados_monto) > 0:
                for cliente in resultados_monto:
                    print(f"- Barrio: {cliente[0]} | Cliente: {cliente[1]} | Piso: {cliente[2]} | Dpto: {cliente[3]} | Total: ${cliente[6]}")
            else:
                print("No se encontraron clientes con ese monto.")  