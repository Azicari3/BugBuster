import menu as m
import time as t
def client_ranking(baseDeDatos):
    '''Objetivo: Ordenar los registros de mayor a menor por precio acumulado y mostrar el ranking.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
     '''
    if len(baseDeDatos) == 0:
        print("No hay registros de clientes, volviendo al menu principal....")
        t.sleep(2)
        return  m.menu_art(), m.main_menu(), 
    else:
        ranking = sorted(baseDeDatos, key = lambda cliente: cliente[6], reverse= True)
        print()
        print("\n---CLASIFICACIÓN DE CLIENTES POR FACTURACIÓN---\n")
        print()
        contador = 1
        
        for cliente in (ranking):
            p =  "Si" if cliente[7] == True  else  "No"
            print (f" {contador}  Barrio {cliente[0]}, Calle {cliente[1]}, Piso {cliente[2]}, Dpto {cliente[3]}, Contrato {cliente[4]}, Servicios: {cliente[5]}|  ${cliente[6]}, Premium: {p} ")
            contador += 1


from validations import validar_telefono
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
        
        while not (opcion.isdigit() and menu_range(int(opcion), 0, 4)):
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
            while not re.match(r"^[A-Z]{1,2}$", dpto_buscado):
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

                        if cliente[5] == "Trimestral":
                            precio_base = precio_base * 0.90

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
            monto_buscado = float(input("Ingrese el monto a buscar: $"))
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


