import re
from validations import menu_range, validar_telefono

def buscar_cliente(baseDeDatos):
    """
    Objetivo: Buscar un cliente por calle/piso/dpto, barrio, monto exacto o teléfono, con opción de agregar servicios.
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
        print("4. Buscar por Teléfono")
        print("0. Volver al menú principal")
        
        opcion = input("Seleccione una opción (0-4): ")
        
        while not (opcion.isdigit() and menu_range(0, int(opcion), 4)):
            print("Opción inválida. Ingresá un número del 0 al 4.")
            opcion = input("Seleccione una opción (0-4): ")

        opcion = int(opcion)

        if opcion == 0:
            break
            
        elif opcion == 1:
            calle_buscada = input("Calle: ").title()
            while calle_buscada == "":
                print("La calle no puede estar vacía.")
                calle_buscada = input("Calle: ").title()
            
            piso_buscado = input("Piso (Ej: PB o número): ").upper()
            while not re.match(r"^(PB|\d{1,2})$", piso_buscado):
                print("Formato de piso inválido.")
                piso_buscado = input("Piso (Ej: PB o número): ").upper()

            dpto_buscado = input("Departamento (Ej: A o B): ").upper()
            while not re.match(r"^[A-Z0-9]{1,4}$", dpto_buscado):
                print("Formato de departamento inválido.")
                dpto_buscado = input("Departamento (Ej: A o B): ").upper()
            
            encontrado = False

            for cliente in baseDeDatos:
                if cliente[2] == calle_buscada and cliente[3] == piso_buscado and cliente[4] == dpto_buscado:
                    encontrado = True
                    print(f"\nCalle: {cliente[2]} | Piso: {cliente[3]} | Dpto: {cliente[4]}")
                    print(f"Tratamientos actuales: {cliente[6]}")
                    print(f"Total a cobrar: ${cliente[7]:,.0f}")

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
                        
                        while not (opcion_tratamiento.isdigit() and menu_range(1, int(opcion_tratamiento), 5)):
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

                        precio_base = calcular_precio_final(precio_base, cliente[5])

                        cliente[6].append(tratamiento)
                        cliente[7] += precio_base

                        if cliente[7] >= 25000:
                            cliente[8] = True
                            print("*** ¡Por este monto el cliente ahora es Premium! ***")

                        print(f"\n¡Servicio agregado! Nuevo total a cobrar: ${cliente[7]:,.0f}")
                    break

            if not encontrado:
                print("No se encontró ningún cliente con esa dirección.")

        elif opcion == 2:
            barrio_buscado = input("Ingrese el Barrio a buscar: ").title()
            print("\nResultados:")
            
            resultados_barrio = list(filter(lambda cliente: cliente[1] == barrio_buscado, baseDeDatos))

            if len(resultados_barrio) > 0:
                for cliente in resultados_barrio:
                    print(f"- Calle: {cliente[2]} | Piso: {cliente[3]} | Dpto: {cliente[4]} | Total: ${cliente[7]:,.0f}")
            else:
                print("No se encontraron clientes en ese barrio.")

        elif opcion == 3:
            monto = input("Ingrese el monto a buscar: $")
            while not monto.isdigit():
                print("Por favor, ingrese un monto numérico válido.")
                monto = input("Ingrese el monto a buscar: $")
            monto_buscado = float(monto)
            print("\nResultados:")
            
            resultados_monto = list(filter(lambda cliente: int(cliente[7]) == int(monto_buscado), baseDeDatos))

            if len(resultados_monto) > 0:
                for cliente in resultados_monto:
                    print(f"- Barrio: {cliente[1]} | Calle: {cliente[2]} | Piso: {cliente[3]} | Dpto: {cliente[4]} | Total: ${cliente[7]:,.0f}")
            else:
                print("No se encontraron clientes con ese monto.")

        elif opcion == 4:
            telefono_buscado = input("Ingrese el teléfono a buscar (10 dígitos): ")
            while not validar_telefono(telefono_buscado):
                print("Formato inválido. Deben ser exactamente 10 números.")
                telefono_buscado = input("Ingrese el teléfono a buscar (10 dígitos): ")
            
            print("\nResultados:")
            resultados_telefono = list(filter(lambda cliente: cliente[0] == telefono_buscado, baseDeDatos))

            if len(resultados_telefono) > 0:
                for cliente in resultados_telefono:
                    print(f"- Teléfono: {cliente[0]} | Barrio: {cliente[1]} | Calle: {cliente[2]} | Piso: {cliente[3]} | Dpto: {cliente[4]} | Total: ${cliente[7]:,.0f}")
            else:
                print("No se encontró ningún cliente con ese teléfono.")
