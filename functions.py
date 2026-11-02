import menu as m
import time as t
from functools import reduce
from validations import menu_range
from validations import validar_telefono
from validations import alfabeto
import json

import re
def client_ranking(baseDeDatos):
    '''Objetivo: Ordenar los registros de mayor a menor por precio acumulado y mostrar el ranking.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
     '''
    if len(baseDeDatos) == 0:
        print("No hay registros de clientes, volviendo al menu principal....")
  
        return  m.menu_art(), m.main_menu(), 
    else:
        ranking = sorted(baseDeDatos, key = lambda cliente: cliente[7], reverse= True)
        print()
        print("\n---CLASIFICACIÓN DE CLIENTES POR FACTURACIÓN---\n")
        print()
        contador = 1
        
        for cliente in (ranking):
            p =  "Si" if cliente[8] == True  else  "No"
            print (f" {contador} Tel: {cliente[0]}, Barrio {cliente[1]}, Calle {cliente[2]}, Piso {cliente[3]}, Dpto {cliente[4]}, Contrato {cliente[5]}, Servicios: {cliente[6]}|  ${cliente[7]}, Premium: {p} ")
            contador += 1





def calcular_precio_final(precio_base, contrato):
    """
    Objetivo: Retornar el precio modificado segun el tipo de contrato.
    """
    if contrato == "Trimestral":
        return  precio_base * 3 * 0.90 
    return precio_base

def registrarClientes(baseDeDatos):
    """
    Objetivo: Solicitar datos, calcular costo y agregar registro a la base de datos.
    """
    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║                    REGISTRO DE CLIENTE                   ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  LLene los datos a continuación.                         ║")
    print("╚══════════════════════════════════════════════════════════╝")

    telefono = input("║Teléfono del cliente: ")
    while not validar_telefono(telefono):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Utilice únicamente números y no agregue el código       ║")
        print("║  de país. (Ej: 1145678901).                              ║")   
        print("╚══════════════════════════════════════════════════════════╝")
        telefono = input("║Teléfono del cliente: ")

    barrio = input("║Barrio: ").title()
    while barrio == "":
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Este campo es obligatorio.                              ║")
        print("╚══════════════════════════════════════════════════════════╝")
        barrio = input("║Barrio: ").title()
    calle = input("║Calle: ").title()
    while calle == "":
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Este campo es obligatorio.                              ║")
        print("╚══════════════════════════════════════════════════════════╝")
        calle = input("║Calle: ").title()
    while True:
        try:
            print()
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                 TIPO DE DOMICILIO                        ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  [1] Casa                                                ║")
            print("║  [2] Departamento /Propiedad Horizontal                  ║")
            print("╚══════════════════════════════════════════════════════════╝")      
            tipo_dom = int(input("║OPCIÓN DE OPERADOR:"))
            while  tipo_dom != 1 and tipo_dom != 2:
                
                print("╔══════════════════════════════════════════════════════════╗")
                print("║                    FORMATO INVÁLIDO                      ║")
                print("╠══════════════════════════════════════════════════════════╣")
                print("║  Elija una opción existente.                             ║")
                print("╚══════════════════════════════════════════════════════════╝")
                               
                
                print("╔══════════════════════════════════════════════════════════╗")
                print("║                  TIPO DE DOMICILIO                       ║")
                print("╠══════════════════════════════════════════════════════════╣")
                print("║  [1] Casa                                                ║")
                print("║  [2] Departamento /Propiedad Horizontal                  ║")
                print("╚══════════════════════════════════════════════════════════╝")      
                tipo_dom = int(input("║OPCIÓN DE OPERADOR:"))
                    
            if tipo_dom == 2:
                print()
                print("╔══════════════════════════════════════════════════════════╗")
                print("║                  DATOS DEL DEPARTAMENTO                  ║")
                print("╠══════════════════════════════════════════════════════════╣")
                dptos = int(input("║Cantidad de departamentos a fumigar: "))
                while dptos <= 0:
                    print("╔══════════════════════════════════════════════════════════╗")
                    print("║                    FORMATO INVÁLIDO                      ║")
                    print("╠══════════════════════════════════════════════════════════╣")
                    print("║  Elija una opción existente.                             ║")
                    print("╚══════════════════════════════════════════════════════════╝")
                    print("╔══════════════════════════════════════════════════════════╗")
                    print("║                  DATOS DEL DEPARTAMENTO                  ║")
                    print("╠══════════════════════════════════════════════════════════╣")
                    dptos = int(input("║Cantidad de departamentos a fumigar: "))
                dptos_cargar = []
                
                for i in range(dptos):
                    print()
                    print("╔══════════════════════════════════════════════════════════╗")
                    print(f"          ---DEPARTAMENTO {i+1} DE {dptos} ---            ")
                    print("╠══════════════════════════════════════════════════════════╣")
                    
                    piso = input("║Piso: ").upper()
                    while piso == "":
                        print("║EL PISO NO PUEDE ESTAR VACÍO║")
                        piso = input("Piso: ").upper()
                    dpto = input("║Departamento: ").upper()
                    dptos_cargar.append(f"{piso}{dpto}")
                    while dpto == "":
                            print("║EL DEPARTAMENTONO PUEDE ESTAR VACÍO║")
                            dpto = input("║Departamento: ").upper()
                break
            if tipo_dom == 1:
                dpto = "N/A"
                print("╔══════════════════════════════════════════════════════════╗")
                print("║           ║║║║║║║  SELECCIONASTE CASA  ║║║║║║║║          ║")
                print("╠══════════════════════════════════════════════════════════╣")
                break
        except ValueError:
                    print("╔══════════════════════════════════════════════════════════╗")
                    print("║                    FORMATO INVÁLIDO                      ║")
                    print("╠══════════════════════════════════════════════════════════╣")
                    print("║  Ingrese un número entero.                               ║")
                    print("╚══════════════════════════════════════════════════════════╝")
            
    print()
    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║                    TIPO DE CONTRATACIÓN                  ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  [1] Trimestral (10% Descuento)                          ║")
    print("║  [2] Puntual                                             ║")
    print("║══════════════════════════════════════════════════════════║")
    print("║ La contratación trimestral incluye 3 meses de control    ║") 
    print("║ y fumigación con un 10% de descuento sobre el total.     ║")
    print("╠══════════════════════════════════════════════════════════╣")
    opcion_contrato = input("║OPCIÓN DE OPERADOR: ")
    while opcion_contrato != "1" and opcion_contrato != "2":
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Ingrese una opción existente.                           ║")
        print("╚══════════════════════════════════════════════════════════╝")
        opcion_contrato = input("Seleccione una opción (1-2): ")
    if opcion_contrato == "1":
        contrato = "Trimestral"
    else:
        contrato = "Puntual"

    precio_acumulado_depto = 0
    lista_tratamientos = []
    agregar_otro = "S"
    while agregar_otro == "S":
        print("╔══════════════════════════════════════════════════════════╗")
        print("║               SELECCIONE TRATAMIENTO                     ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  [1]Roedores   ($10.000/depto)                           ║")
        print("║  [2]Cucarachas ($12.000/depto)                           ║")
        print("║  [3]Hormigas   ($11.000/depto)                           ║") 
        print("║  [4]Generales  ($20.000/depto)                           ║")
        print("║  [5]Todos      ($30.000/depto)                           ║")
        print("╚══════════════════════════════════════════════════════════╝")
        

        opcion_tratamiento = input("║OPCIÓN DE OPERADOR: ")
        while opcion_tratamiento not in ["1", "2", "3", "4", "5"]:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Ingrese una opción existente.                           ║")
            print("╚══════════════════════════════════════════════════════════╝")
            opcion_tratamiento = input("║OPCIÓN DE OPERADOR: ")
            
            
        print("╔══════════════════════════════════════════════════════════╗")
        print("║     Nombre y apellido del cliente/persona jurídica       ║")
        print("╠══════════════════════════════════════════════════════════╣")          
        client_name = (input("║OPCIÓN OPERADOR: "))
        while not re.match(alfabeto,client_name):
            print()
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Introduzca únicamente texto.                            ║")
            print("╚══════════════════════════════════════════════════════════╝")   
            print()
            print()
            print("╔══════════════════════════════════════════════════════════╗")
            print("║     Nombre y apellido del cliente/persona jurídica       ║")
            print("╠══════════════════════════════════════════════════════════╣")          
            client_name = (input("║OPCIÓN OPERADOR: "))
       
            
       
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
        precio_final = calcular_precio_final(precio_acumulado_depto, contrato)
        cliente_premium = "No"
        if precio_final >= 25000:
            cliente_premium = "Si"

         
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║     //////TRATAMIENTO REGISTRADO CORRECTAMENTE               ║")
        print("╠══════════════════════════════════════════════════════════════╣") 
        print(f"║ -A nombre de {client_name}                                   ")                
        print(f"║ -Teléfono:  {telefono}                                       ")
        print(f"║ -Barrio: {barrio}                                            ")
        print(f"║ -Calle: {calle}                                              ")
        print(f"║ -dpto: {dptos_cargar}                                                ")
        print(f"║ -Contrato: {contrato}                                        ")
        print(f"║ -Tratamientos: {lista_tratamientos}                          ")
        print(f"║ -Premiun: {cliente_premium}                                  ")
        print(F"╠═════════════════════════════════════════════════════════════╣") 
        print(f"║ PRECIO FINAL: ARS$ {precio_final}                                 ")
        print(F"╚═════════════════════════════════════════════════════════════╝")
        
        try:
            archivo = open("client_db.json", "w", encoding="utf-8")
            data = {"name" : client_name,
                    "number": telefono,
                    "town":barrio,
                    "street":calle,
                    "dep": dptos_cargar,
                    "contract": contrato,
                    "service": lista_tratamientos,
                    "type": cliente_premium,
                    "charge": precio_final
                    }
            json.dump(data,archivo,indent=4) 
            archivo.close
                   
        except FileNotFoundError:
            print()
        
        if tratamiento == "Todos":
            agregar_otro = "N"
        else:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║               AÑADIR OTRO TRATAMIENTO?                   ║")
            print("╠══════════════════════════════════════════════════════════╣") 
            agregar_otro = input("║OPCIÓN DE OPERADOR (S/N):  ").upper()

    


    nuevo_registro = [telefono, barrio, calle, piso, dpto, contrato, lista_tratamientos, precio_final, cliente_premium]


    baseDeDatos.append(nuevo_registro)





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
        
        while not (opcion.isdigit()) and menu_range(int (0, opcion, 4)):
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
                        
                        while not (opcion_tratamiento.isdigit() and menu_range(1,int(opcion_tratamiento), 5)):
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


def obtenerCobros(baseDeDatos):
    """
    Objetivo: Armar una lista nueva con el importe cobrado en cada registro, sin modificar la base de datos.
    Entrada: baseDeDatos — lista de registros del sistema.
    Salida: lista con los importes cobrados a cada departamento.
    """
    return list(map(lambda registro: registro[7], baseDeDatos))


def calcularTotal(cobros):
    """
    Objetivo: Sumar todos los importes de una lista de cobros.
    Entrada: cobros — lista de importes.
    Salida: la suma de los importes. Devuelve 0 si la lista está vacía.
    """
    if len(cobros) == 0:
        return 0
    return reduce(lambda acumulado, cobro: acumulado + cobro, cobros)


def calcularPromedio(cobros):
    """
    Objetivo: Calcular el promedio de una lista de cobros.
    Entrada: cobros — lista de importes.
    Salida: el promedio de los importes. Devuelve 0 si la lista está vacía.
    """
    if len(cobros) == 0:
        return 0
    return calcularTotal(cobros) / len(cobros)


def contarTratamientos(baseDeDatos):
    """
    Objetivo: Contar cuántos tratamientos se aplicaron en total entre todos los departamentos.
    Entrada: baseDeDatos — lista de registros del sistema.
    Salida: cantidad total de tratamientos aplicados.
    """
    cantidades = list(map(lambda registro: len(registro[6]), baseDeDatos))
    return calcularTotal(cantidades)


def filtrarPorContrato(baseDeDatos, contrato):
    """
    Objetivo: Separar los registros que corresponden a un tipo de contrato.
    Entrada: baseDeDatos — lista de registros del sistema; contrato — "Trimestral" o "Puntual".
    Salida: lista nueva con los registros de ese contrato.
    """
    return list(filter(lambda registro: registro[5] == contrato, baseDeDatos))


def filtrarPremium(baseDeDatos):
    """
    Objetivo: Separar los registros que quedaron clasificados como Premium.
    Entrada: baseDeDatos — lista de registros del sistema.
    Salida: lista nueva con los registros Premium.
    """
    return list(filter(lambda registro: registro[8] == True, baseDeDatos))


def mostrarResumenContrato(baseDeDatos, contrato):
    """
    Objetivo: Mostrar la cantidad de servicios, el total y el promedio cobrado para un tipo de contrato.
    Entrada: baseDeDatos — lista de registros del sistema; contrato — "Trimestral" o "Puntual".
    Salida: ninguno
    """
    registros = filtrarPorContrato(baseDeDatos, contrato)
    cobros = obtenerCobros(registros)

    if len(cobros) == 0:
        print(f"  {contrato}: sin servicios registrados")
    else:
        total = calcularTotal(cobros)
        promedio = calcularPromedio(cobros)
        print(f"  {contrato}: {len(cobros)} servicios | Total: ${total:,.0f} | Promedio: ${promedio:,.0f}")


def verEstadisticas(baseDeDatos):
    """
    Objetivo: Mostrar los totales y promedios cobrados en el día, con el desglose por tipo de contrato y por clientes Premium.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """
    if len(baseDeDatos) == 0:
        print("No hay registros cargados.")
        return

    cobros = obtenerCobros(baseDeDatos)
    cantidad = len(cobros)
    recaudacion = calcularTotal(cobros)
    promedio = calcularPromedio(cobros)
    tratamientos = contarTratamientos(baseDeDatos)

    print("\n--- ESTADÍSTICAS DEL DÍA ---")
    print(f"Servicios registrados:      {cantidad}")
    print(f"Tratamientos aplicados:     {tratamientos}")
    print(f"Tratamientos por servicio:  {tratamientos / cantidad:.2f}")
    print(f"Recaudación total:          ${recaudacion:,.0f}")
    print(f"Promedio por departamento:  ${promedio:,.0f}")

    print("\nDesglose por tipo de contrato:")
    mostrarResumenContrato(baseDeDatos, "Trimestral")
    mostrarResumenContrato(baseDeDatos, "Puntual")

    print("\nClientes Premium:")
    registrosPremium = filtrarPremium(baseDeDatos)
    if len(registrosPremium) == 0:
        print("  Todavía no hay servicios clasificados como Premium.")
    else:
        cobrosPremium = obtenerCobros(registrosPremium)
        totalPremium = calcularTotal(cobrosPremium)
        porcentajeCantidad = len(registrosPremium) * 100 / cantidad
        porcentajeRecaudacion = totalPremium * 100 / recaudacion
        print(f"  Cantidad:            {len(registrosPremium)} de {cantidad} ({porcentajeCantidad:.1f}% de los servicios)")
        print(f"  Recaudación Premium: ${totalPremium:,.0f} ({porcentajeRecaudacion:.1f}% de la recaudación)")
        print(f"  Promedio Premium:    ${calcularPromedio(cobrosPremium):,.0f}")


def buscarExtremos(cobros):
    """
    Objetivo: Obtener el importe más alto y el más bajo de una lista de cobros.
    Entrada: cobros — lista de importes.
    Salida: dos valores, el importe máximo y el importe mínimo.
    """
    return max(cobros), min(cobros)


def filtrarPorCobro(baseDeDatos, importe):
    """
    Objetivo: Buscar todos los registros cuyo cobro coincida con un importe dado.
    Entrada: baseDeDatos — lista de registros del sistema; importe — monto a buscar.
    Salida: lista nueva con los registros que cobraron ese importe.
    """
    return list(filter(lambda registro: registro[7] == importe, baseDeDatos))


def mostrarDirecciones(registros):
    """
    Objetivo: Mostrar la dirección y el contrato de cada registro de una lista.
    Entrada: registros — lista de registros a mostrar.
    Salida: ninguno
    """
    for registro in registros:
        print(f"    {registro[2]} | Piso {registro[3]} | Dpto {registro[4]} | Barrio: {registro[1]} | Contrato: {registro[5]}")


def verExtremos(baseDeDatos):
    """
    Objetivo: Mostrar el mayor y el menor cobro del día junto con todos los departamentos que alcanzaron esos importes.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """
    if len(baseDeDatos) == 0:
        print("No hay registros cargados.")
        return

    cobros = obtenerCobros(baseDeDatos)
    cobroMaximo, cobroMinimo = buscarExtremos(cobros)

    print("\n--- COBROS EXTREMOS DEL DÍA ---")

    registrosMaximo = filtrarPorCobro(baseDeDatos, cobroMaximo)
    print(f"Mayor cobro: ${cobroMaximo:,.0f}")
    mostrarDirecciones(registrosMaximo)
    if len(registrosMaximo) > 1:
        print(f"    ({len(registrosMaximo)} departamentos empatados en el mayor cobro)")

    registrosMinimo = filtrarPorCobro(baseDeDatos, cobroMinimo)
    print(f"\nMenor cobro: ${cobroMinimo:,.0f}")
    mostrarDirecciones(registrosMinimo)
    if len(registrosMinimo) > 1:
        print(f"    ({len(registrosMinimo)} departamentos empatados en el menor cobro)")

    print(f"\nDiferencia entre el mayor y el menor: ${cobroMaximo - cobroMinimo:,.0f}")

def alerta_tratamiento(baseDeDatos):
    """
    Objetivo: Filtrar clientes con contratos próximos a vencer (30 días Puntual / 90 días Trimestral).
    Aplica: Diccionarios (dict), conjuntos (set) para teléfonos únicos y excepciones (try / except).
    """
    if len(baseDeDatos) == 0:
        print("No hay registros cargados en el sistema.")
        return

    # Diccionario con los días de vigencia según el tipo de contrato
    vigencia_contratos = {
        "Puntual": 30,
        "Trimestral": 90
    }

    while True:
        try:
            print()
            print("╔══════════════════════════════════════════════════════════╗")
            print("║            ALERTA DE VENCIMIENTO DE TRATAMIENTOS         ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  [1] Contratos Puntuales (Vencimiento: 30 días)          ║")
            print("║  [2] Contratos Trimestrales (Vencimiento: 90 días)       ║")
            print("║  [3] Ver todas las alertas (30 y 90 días)                ║")
            print("║  [0] Volver al menú principal                            ║")
            print("╚══════════════════════════════════════════════════════════╝")

            opcion = int(input("║OPCIÓN DE OPERADOR: "))
            if opcion < 0 or opcion > 3:
                raise ValueError("La opción debe estar entre 0 y 3.")

            if opcion == 0:
                break

            dias_transcurridos = int(input("║Ingrese días transcurridos desde el servicio (ej: 25): "))
            if dias_transcurridos < 0:
                raise ValueError("Los días transcurridos no pueden ser negativos.")

            # Conjuntos (set) para almacenar teléfonos únicos sin duplicados
            telefonos_puntuales = set()
            telefonos_trimestrales = set()
            
            # Lista de diccionarios para guardar los contratos en alerta
            alertas_detectadas = []

            for registro in baseDeDatos:
                contrato = registro[5]
                
                # Filtramos según la opción elegida por el operador
                if (opcion == 1 and contrato != "Puntual") or (opcion == 2 and contrato != "Trimestral"):
                    continue

                # Obtenemos los días totales desde el diccionario (30 o 90)
                dias_totales = vigencia_contratos.get(contrato, 30)
                dias_restantes = dias_totales - dias_transcurridos

                # Si faltan 15 días o menos para vencer (o ya venció), generamos la alerta
                if dias_restantes <= 15:
                    alerta_dict = {
                        "telefono": registro[0],
                        "barrio": registro[1],
                        "calle": registro[2],
                        "piso": registro[3],
                        "dpto": registro[4],
                        "contrato": contrato,
                        "vigencia": dias_totales,
                        "dias_restantes": dias_restantes
                    }
                    alertas_detectadas.append(alerta_dict)

                    # Guardamos el teléfono en su conjunto correspondiente
                    if contrato == "Puntual":
                        telefonos_puntuales.add(registro[0])
                    else:
                        telefonos_trimestrales.add(registro[0])

            print("\n╔══════════════════════════════════════════════════════════╗")
            print("║                 REPORTE DE ALERTAS ACTIVAS               ║")
            print("╚══════════════════════════════════════════════════════════╝")

            if len(alertas_detectadas) == 0:
                print("  No hay servicios próximos a vencer (<= 15 días) para este criterio.")
            else:
                for alerta in alertas_detectadas:
                    if alerta["dias_restantes"] < 0:
                        estado = f"VENCIDO hace {abs(alerta['dias_restantes'])} días"
                    elif alerta["dias_restantes"] == 0:
                        estado = "VENCE HOY"
                    else:
                        estado = f"Vence en {alerta['dias_restantes']} días"

                    print(f"- [{alerta['contrato']} - {alerta['vigencia']} días] | "
                          f"Calle: {alerta['calle']} (Piso {alerta['piso']} Dpto {alerta['dpto']}) | "
                          f"Barrio: {alerta['barrio']} | Tel: {alerta['telefono']} -> {estado}")

                # Operación de Unión de conjuntos para obtener el total de teléfonos únicos
                telefonos_unicos = telefonos_puntuales.union(telefonos_trimestrales)
                print("\n------------------------------------------------------------")
                print(f"Total de departamentos en alerta: {len(alertas_detectadas)}")
                print(f"Teléfonos únicos a contactar ({len(telefonos_unicos)}): {telefonos_unicos}")
                print("------------------------------------------------------------")

        except ValueError as error:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    ERROR DE INGRESO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print(f"║  Detalle: {error}")
            print("║  Ingrese únicamente números enteros válidos.             ║")
            print("╚══════════════════════════════════════════════════════════╝")