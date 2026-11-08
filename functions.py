from functools import reduce
from validations import menu_range
from validations import validar_telefono
from validations import alfabeto
from validations import solo_letras
from datetime import datetime, timedelta
import json

import re
def client_ranking(baseDeDatos):
    '''Objetivo: Ordenar los registros de mayor a menor por precio acumulado y mostrar el ranking.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    '''
    if len(baseDeDatos) == 0:
        print("No hay registros de clientes, volviendo al menu principal....")
        return
    else:
        ranking = sorted(baseDeDatos, key = lambda cliente: cliente["total"], reverse= True)
        print("\n---CLASIFICACIÓN DE CLIENTES POR FACTURACIÓN---\n")
        contador = 1
        
        for cliente in ranking:
            print (f" {contador} Tel: {cliente['telefono']}, Barrio {cliente['barrio']}, Calle {cliente['calle']}, Piso {cliente['piso']}, Dpto {cliente['dpto']}, Contrato {cliente['contrato']}, Servicios: {cliente['tratamientos']}|  ${cliente['total']}, Premium: {cliente['premium']} ")
            contador += 1





APLICACIONES_TRIMESTRAL = 3
DESCUENTO_TRIMESTRAL = 0.90

def calcular_precio_final(precio_base, contrato):
    """
    Objetivo: Retornar el precio modificado segun el tipo de contrato.
    El contrato Trimestral cubre 3 aplicaciones y tiene 10% de descuento;
    el Puntual es una sola aplicacion sin descuento.
    """
    if contrato == "Trimestral":
        return precio_base * APLICACIONES_TRIMESTRAL * DESCUENTO_TRIMESTRAL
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
                dptos_cargar = "N/A"
                piso = ""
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
            with open("client_db.json", "r", encoding="utf-8") as archivo:
                     lista = json.load(archivo)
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
            lista.append(data) 
            
            with open("client_db.json", "w", encoding="utf-8") as archivo:
               json.dump(lista,archivo, indent= 4, ensure_ascii= False)    
        except FileNotFoundError:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║   |||||||||||||||||ERROR DE PROGRAMA |||||||||||||||||   ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Se detectó una corrupción en los archivos del programa. ║")          
            print("║  Porfavor reinstale el programa o pongase en contacto    ║")
            print("║  con su soporte técnico.                                 ║")
            print("╠══════════════════════════════════════════════════════════╣")
        
        if tratamiento == "Todos":
            agregar_otro = "N"
        else:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║               AÑADIR OTRO TRATAMIENTO?                   ║")
            print("╠══════════════════════════════════════════════════════════╣") 
            agregar_otro = input("║OPCIÓN DE OPERADOR (S/N):  ").upper()





    fecha_actual_str = datetime.now().strftime("%d/%m/%Y")
    try:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FECHA DEL SERVICIO                    ║")
        print("╠══════════════════════════════════════════════════════════╣")
        ingreso_fecha = input("║ Fecha (DD/MM/YYYY) o presione ENTER para HOY: ").strip()
        if ingreso_fecha:
            fecha_valida = datetime.strptime(ingreso_fecha, "%d/%m/%Y")
            fecha_servicio_str = fecha_valida.strftime("%d/%m/%Y")
        else:
            fecha_servicio_str = fecha_actual_str
    except ValueError:
        print("║ Formato inválido. Se utilizará la fecha de hoy.          ║")
        fecha_servicio_str = fecha_actual_str
    print("╚══════════════════════════════════════════════════════════╝")

    # Estructura final en DICCIONARIO
    nuevo_registro = {
        "telefono": telefono,
        "barrio": barrio,
        "calle": calle,
        "piso": piso,
        "dpto": dptos_cargar, 
        "contrato": contrato,
        "tratamientos": lista_tratamientos,
        "total": precio_final,
        "premium": cliente_premium,
        "fecha_servicio": fecha_servicio_str  
    }

    baseDeDatos.append(nuevo_registro)


    # Guardado JSON de TODA la base de datos junta
    try:
        import json
        archivo = open("client_db.json", "w", encoding="utf-8")
        json.dump(baseDeDatos, archivo, indent=4) 
        archivo.close() 
    except Exception as e:
        print(f"Error al guardar en JSON: {e}")



def buscar_cliente(baseDeDatos):
    """
    Objetivo: Buscar un cliente por calle/piso/dpto, barrio, monto exacto o teléfono, con opción de agregar servicios.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """

    try:
        if len(baseDeDatos) == 0:
            print("No hay registros en el sistema.")
            return

        while True:
            print("╔═══════════════════════════════════════════════════════════════╗")
            print("║                 BÚSQUEDA DE CLIENTES                          ║")
            print("╠═══════════════════════════════════════════════════════════════╣")
            print("║ [1] Buscar por Calle, Piso y Dpto (Permite agregar servicios) ║")          
            print("║ [2] Buscar por barrio                                         ║")
            print("║ [3] Buscar por importe                                        ║")
            print("║ [4] Buscar por teléfono                                       ║")
            print("║ [0] Regresar al menú                                          ║")
            print("╠═══════════════════════════════════════════════════════════════╣")
            
            opcion = input("║OPCIÓN OPERADOR: ")
            
            while not (opcion.isdigit() and menu_range(0, int(opcion), 4)):
                print("╔══════════════════════════════════════════════════════════╗")
                print("║                    FORMATO INVÁLIDO                      ║")
                print("╠══════════════════════════════════════════════════════════╣")
                print("║  Elija una opción existente (0 al 4).                    ║")
                print("╚══════════════════════════════════════════════════════════╝")
                opcion = input("║OPCIÓN OPERADOR: ")

            opcion = int(opcion)

            if opcion == 0:
                break
                
            elif opcion == 1:
                calle_buscada = input("║CALLE: ").title()
                while calle_buscada == "":
                    print("╔══════════════════════════════════════════════════════════╗")
                    print("║                    FORMATO INVÁLIDO                      ║")
                    print("╠══════════════════════════════════════════════════════════╣")
                    print("║  El campo no puede estar vacío.                          ║")
                    print("╚══════════════════════════════════════════════════════════╝")
                    calle_buscada = input("║CALLE: ").title()
                
                piso_buscado = input("║Piso (Ej: PB o número): ").upper()
                while not re.match(r"^(PB|\d{1,2})$", piso_buscado):
                    print("╔══════════════════════════════════════════════════════════╗")
                    print("║                    FORMATO INVÁLIDO                      ║")
                    print("╠══════════════════════════════════════════════════════════╣")
                    print("║  Formato de piso inválido.                               ║")
                    print("╚══════════════════════════════════════════════════════════╝")
                    piso_buscado = input("║Piso (Ej: PB o número): ").upper()

                dpto_buscado = input("║Departamento (Ej: A o B): ").upper()
                
                encontrado = False

                for cliente in baseDeDatos:
                    if cliente["calle"] == calle_buscada and cliente["piso"] == piso_buscado and (dpto_buscado in cliente["dpto"] or cliente["dpto"] == dpto_buscado):
                        encontrado = True
                        print(f"\nCalle: {cliente['calle']} | Piso: {cliente['piso']} | Dpto: {cliente['dpto']}")
                        print(f"Tratamientos actuales: {cliente['tratamientos']}")
                        print(f"Total a cobrar: ${cliente['total']:,.0f}")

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

                            precio_servicio = calcular_precio_final(precio_base, cliente["contrato"])

                            cliente["tratamientos"].append(tratamiento)
                            cliente["total"] += precio_servicio

                            if cliente["total"] >= 25000:
                                cliente["premium"] = "Si"
                                print("*** ¡Por este monto el cliente ahora es Premium! ***")

                            print(f"\n¡Servicio agregado! Nuevo total a cobrar: ${cliente['total']:,.0f}")
                        break

                if not encontrado:
                    print("No se encontró ningún cliente con esa dirección.")

            elif opcion == 2:
                barrio_buscado = input("Ingrese el Barrio a buscar: ").title()
                print("\nResultados:")
                resultados_barrio = list(filter(lambda cliente: cliente["barrio"] == barrio_buscado, baseDeDatos))

                if len(resultados_barrio) > 0:
                    for cliente in resultados_barrio:
                        print(f"- Calle: {cliente['calle']} | Piso: {cliente['piso']} | Dpto: {cliente['dpto']} | Total: ${cliente['total']:,.0f}")
                else:
                    print("No se encontraron clientes en ese barrio.")

            elif opcion == 3:
                monto_buscado = input("Ingrese el monto a buscar: $")
                while not monto_buscado.replace(".", "", 1).isdigit():
                    print("Monto invalido. Ingrese un numero.")
                    monto_buscado = input("Ingrese el monto a buscar: $")
                monto_buscado = float(monto_buscado)
                print("\nResultados:")
                resultados_monto = list(filter(lambda cliente: int(cliente["total"]) == int(monto_buscado), baseDeDatos))

                if len(resultados_monto) > 0:
                    for cliente in resultados_monto:
                        print(f"- Barrio: {cliente['barrio']} | Calle: {cliente['calle']} | Piso: {cliente['piso']} | Dpto: {cliente['dpto']} | Total: ${cliente['total']:,.0f}")
                else:
                    print("No se encontraron clientes con ese monto.")

            elif opcion == 4:
                telefono_buscado = input("Ingrese el teléfono a buscar (10 dígitos): ")
                while not validar_telefono(telefono_buscado):
                    print("Formato inválido. Deben ser exactamente 10 números.")
                    telefono_buscado = input("Ingrese el teléfono a buscar (10 dígitos): ")
                
                print("\nResultados:")
                resultados_telefono = list(filter(lambda cliente: cliente["telefono"] == telefono_buscado, baseDeDatos))

                if len(resultados_telefono) > 0:
                    for cliente in resultados_telefono:
                        print(f"- Teléfono: {cliente['telefono']} | Barrio: {cliente['barrio']} | Calle: {cliente['calle']} | Piso: {cliente['piso']} | Dpto: {cliente['dpto']} | Total: ${cliente['total']:,.0f}")
                else:
                    print("No se encontró ningún cliente con ese teléfono.")

    except Exception:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║              NO HAY REGISTROS DE CLIENTES                ║")
        print("╚══════════════════════════════════════════════════════════╝")
        m.menu_art()
        m.main_menu()
        return

    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║                 BÚSQUEDA DE CLIENTES                          ║")
    print("╠═══════════════════════════════════════════════════════════════╣")
    print("║ [1] Buscar por Calle                                          ║")
    print("║ [2] Buscar por barrio                                         ║")
    print("║ [3] Buscar por importe                                        ║")
    print("║ [4] Buscar por teléfono                                       ║")
    print("║ [0] Regresar al menú                                          ║")
    print("╠═══════════════════════════════════════════════════════════════╣")

    try:
        opcion = int(input("║OPCIÓN OPERADOR: "))
    except ValueError:
        opcion = -1
    while opcion not in (0, 1, 2, 3, 4):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Elija una opción existente.                             ║")
        print("╚══════════════════════════════════════════════════════════╝")
        try:
            opcion = int(input("║OPCIÓN OPERADOR: "))
        except ValueError:
            opcion = -1

    if opcion == 0:
        return

    elif opcion == 1:
        calle_buscada = input("║CALLE: ").strip()
        while not re.search(r"[A-Za-zÁÉÍÓÚáéíóúÑñ]", calle_buscada):
            print("║  La calle no puede estar vacía y debe tener letras.")
            calle_buscada = input("║CALLE: ").strip()
  
        
        encontrados = 0
        for cliente in contenido:
            if cliente["street"].lower() == calle_buscada.lower():
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                        CLIENTE ENCONTRADO                    ║")
                print("╠══════════════════════════════════════════════════════════════╣")
                print(f"║ -A nombre de: {cliente['name']}")
                print(f"║ -Teléfono: {cliente['number']}")
                print(f"║ -Barrio: {cliente['town']}")
                print(f"║ -Calle: {cliente['street']}")
                print(f"║ -Dpto: {cliente['dep']}")
                print(f"║ -Contrato: {cliente['contract']}")
                print(f"║ -Tratamientos: {', '.join(cliente['service'])}")
                print(f"║ -Premium: {cliente['type']}")
                print("╠══════════════════════════════════════════════════════════════╣")
                print(f"║ PRECIO FINAL: ARS$ {cliente['charge']}")
                print("╚══════════════════════════════════════════════════════════════╝")
                encontrados += 1

            if encontrados == 0:
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                 NO SE ENCONTRARON CLIENTES                   ║")
                print("╠══════════════════════════════════════════════════════════════╣")
                    
            return

       

                        
                        


    elif opcion == 2:
        barrio_buscado = input("║BARRIO: ").strip()
        while not solo_letras(barrio_buscado) :
            print("║  EL BARRIO NO PUEDE ESTAR VACIO Y DEBEN SER SOLO LETRAS.")
            barrio_buscado = input("║BARRIO: ").strip()

        
        encontrados = 0
        for cliente in contenido:
            if cliente["town"].lower() == barrio_buscado.lower():
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                        CLIENTE ENCONTRADO                    ║")
                print("╠══════════════════════════════════════════════════════════════╣")
                print(f"║ -A nombre de: {cliente['name']}")
                print(f"║ -Teléfono: {cliente['number']}")
                print(f"║ -Barrio: {cliente['town']}")
                print(f"║ -Calle: {cliente['street']}")
                print(f"║ -Dpto: {cliente['dep']}")
                print(f"║ -Contrato: {cliente['contract']}")
                print(f"║ -Tratamientos: {', '.join(cliente['service'])}")
                print(f"║ -Premium: {cliente['type']}")
                print("╠══════════════════════════════════════════════════════════════╣")
                print(f"║ PRECIO FINAL: ARS$ {cliente['charge']}")
                print("╚══════════════════════════════════════════════════════════════╝")
                encontrados += 1

            if encontrados == 0:
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                 NO SE ENCONTRARON CLIENTES                   ║")
                print("╠══════════════════════════════════════════════════════════════╣")
                    
        return


    elif opcion == 3:
        monto_valido = False
        while not monto_valido:
            try:
                monto_buscado = float(input("║IMPORTE: "))
                if monto_buscado <= 0:
                    print("║EL IMPORTE DEBE SER MAYOR A 0.")
                else:
                    monto_valido = True
            except ValueError:
                print("║IMPORTE INVÁLIDO. INGRESE SOLO NÚMEROS.")

        
        encontrados = 0
        for cliente in contenido:
            if cliente["charge"] == monto_buscado:
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                        CLIENTE ENCONTRADO                    ║")
                print("╠══════════════════════════════════════════════════════════════╣")
                print(f"║ -A nombre de: {cliente['name']}")
                print(f"║ -Teléfono: {cliente['number']}")
                print(f"║ -Barrio: {cliente['town']}")
                print(f"║ -Calle: {cliente['street']}")
                print(f"║ -Dpto: {cliente['dep']}")
                print(f"║ -Contrato: {cliente['contract']}")
                print(f"║ -Tratamientos: {', '.join(cliente['service'])}")
                print(f"║ -Premium: {cliente['type']}")
                print("╠══════════════════════════════════════════════════════════════╣")
                print(f"║ PRECIO FINAL: ARS$ {cliente['charge']}")
                print("╚══════════════════════════════════════════════════════════════╝")
                encontrados += 1

            if encontrados == 0:
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                 NO SE ENCONTRARON CLIENTES                   ║")
                print("╠══════════════════════════════════════════════════════════════╣")

    elif opcion == 4:
            telefono_buscado = input("║TELÉFONO: ")
            while not validar_telefono(telefono_buscado):
                print("║TELÉFONO INVÁLIDO")
                telefono_buscado = input("║TELÉFONO: ")
    
            
            encontrados = 0
            for cliente in contenido:
                if cliente["number"] == telefono_buscado:
                    print("╔══════════════════════════════════════════════════════════════╗")
                    print("║                        CLIENTE ENCONTRADO                    ║")
                    print("╠══════════════════════════════════════════════════════════════╣")
                    print(f"║ -A nombre de: {cliente['name']}")
                    print(f"║ -Teléfono: {cliente['number']}")
                    print(f"║ -Barrio: {cliente['town']}")
                    print(f"║ -Calle: {cliente['street']}")
                    print(f"║ -Dpto: {cliente['dep']}")
                    print(f"║ -Contrato: {cliente['contract']}")
                    print(f"║ -Tratamientos: {', '.join(cliente['service'])}")
                    print(f"║ -Premium: {cliente['type']}")
                    print("╠══════════════════════════════════════════════════════════════╣")
                    print(f"║ PRECIO FINAL: ARS$ {cliente['charge']}")
                    print("╚══════════════════════════════════════════════════════════════╝")
                    encontrados += 1
    
                if encontrados == 0:
                    print("╔══════════════════════════════════════════════════════════════╗")
                    print("║                 NO SE ENCONTRARON CLIENTES                   ║")
                    print("╠══════════════════════════════════════════════════════════════╣")

def obtenerCobros(baseDeDatos):
   """
    Objetivo: Armar una lista nueva con el importe cobrado en cada registro, sin modificar la base de datos.
    Entrada: baseDeDatos — lista de registros del sistema.
    Salida: lista con los importes cobrados a cada departamento.
    """
    return list(map(lambda registro: registro["total"], baseDeDatos))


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
    cantidades = list(map(lambda registro: len(registro["tratamientos"]), baseDeDatos))
    return calcularTotal(cantidades)


def filtrarPorContrato(baseDeDatos, contrato):
    """
    Objetivo: Separar los registros que corresponden a un tipo de contrato.
    Entrada: baseDeDatos — lista de registros del sistema; contrato — "Trimestral" o "Puntual".
    Salida: lista nueva con los registros de ese contrato.
    """
    return list(filter(lambda registro: registro["contrato"] == contrato, baseDeDatos))


def filtrarPremium(baseDeDatos):
    """
    Objetivo: Separar los registros que quedaron clasificados como Premium.
    Entrada: baseDeDatos — lista de registros del sistema.
    Salida: lista nueva con los registros Premium.
    """
    return list(filter(lambda registro: registro["premium"] == "Si", baseDeDatos))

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
    return list(filter(lambda registro: registro["total"] == importe, baseDeDatos))


def mostrarDirecciones(registros):
    """
    Objetivo: Mostrar la dirección y el contrato de cada registro de una lista.
    Entrada: registros — lista de registros a mostrar.
    Salida: ninguno
    """
    for registro in registros:
        print(f"    {registro['calle']} | Piso {registro['piso']} | Dpto {registro['dpto']} | Barrio: {registro['barrio']} | Contrato: {registro['contrato']}")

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

def obtener_lista_vencimientos(baseDeDatos, fecha_consulta=None):
    if fecha_consulta is None:
        fecha_consulta = datetime.now()

    alertas = []
    telefonos_unicos = set()

    for cliente in baseDeDatos:
        fecha_str = cliente.get("fecha_servicio", "01/08/2026")
        
        try:
            fecha_dt = datetime.strptime(fecha_str, "%d/%m/%Y")
        except ValueError:
            fecha_dt = datetime.now()

        dias_transcurridos = (fecha_consulta - fecha_dt).days
        limite_dias = 90 if cliente.get("contrato") == "Trimestral" else 30

        if dias_transcurridos >= limite_dias:
            registro_alerta = (
                cliente.get("telefono"),
                f"{cliente.get('calle')} ({cliente.get('barrio')})",
                cliente.get("contrato"),
                fecha_str,
                dias_transcurridos
            )
            alertas.append(registro_alerta)
            telefonos_unicos.add(cliente.get("telefono"))

    return alertas, telefonos_unicos


def alerta_tratamientos_a_vencer(baseDeDatos):
    if not baseDeDatos:
        print("\n[!] No hay clientes registrados en la base de datos.")
        return

    print("\n==================================================")
    print("    CONTROL DE VENCIMIENTOS Y RE-FUMIGACIÓN       ")
    print("==================================================")

    try:
        ingreso = input("Ingrese la fecha de consulta (DD/MM/YYYY) o presione ENTER para HOY: ").strip()
        if ingreso:
            fecha_consulta = datetime.strptime(ingreso, "%d/%m/%Y")
        else:
            fecha_consulta = datetime.now()
    except ValueError:
        print("[!] Formato de fecha inválido. Se utilizará la fecha del día de hoy.")
        fecha_consulta = datetime.now()

    alertas, telefonos = obtener_lista_vencimientos(baseDeDatos, fecha_consulta)

    if not alertas:
        print(f"\n[✓] Todos los servicios están al día a la fecha {fecha_consulta.strftime('%d/%m/%Y')}.")
    else:
        print(f"\n[!] Clientes a contactar para renovación ({len(alertas)}):")
        print("-" * 75)
        print(f"{'TELÉFONO':<15} | {'DIRECCIÓN':<25} | {'CONTRATO':<12} | {'FECHA':<10} | {'DÍAS':<5}")
        print("-" * 75)
        
        for tel, dir_completa, contrato, f_str, dias in alertas:
            print(f"{tel:<15} | {dir_completa:<25} | {contrato:<12} | {f_str:<10} | {dias} días")
            
        print("-" * 75)
        
        print("\nListado único de WhatsApp / Teléfonos a llamar:")
        for t in telefonos:
            print(f" -> {t}")


# ==========================================================================
#  PRESUPUESTO RAPIDO
#  Cotiza un servicio sin registrarlo: no toca baseDeDatos ni el archivo JSON.
# ==========================================================================

PRECIOS_TRATAMIENTOS = {
    "Roedores": 10000,
    "Cucarachas": 12000,
    "Hormigas": 11000,
    "Generales": 20000,
    "Todos": 30000,
}

DIAS_VALIDEZ_PRESUPUESTO = 7
DIAS_ENTRE_APLICACIONES = 30


def calcularSubtotal(tratamientos):
    """
    Objetivo: Sumar el precio base de una lista de tratamientos, antes de aplicar el contrato.
    Entrada: tratamientos - lista con los nombres de los tratamientos elegidos.
    Salida: la suma de los precios base. Devuelve 0 si la lista esta vacia.
    """
    precios = list(map(lambda nombre: PRECIOS_TRATAMIENTOS[nombre], tratamientos))
    return calcularTotal(precios)


def calcularCronograma(fecha_inicio, cantidad_aplicaciones):
    """
    Objetivo: Armar las fechas estimadas de cada aplicacion, separadas por un intervalo fijo.
    Entrada: fecha_inicio - datetime de la primera aplicacion;
             cantidad_aplicaciones - cuantas visitas incluye el contrato.
    Salida: lista de datetime, una por aplicacion.
    """
    return list(map(lambda numero: fecha_inicio + timedelta(days=DIAS_ENTRE_APLICACIONES * numero),
                    range(cantidad_aplicaciones)))


def armarPresupuesto(tratamientos, cantidad_unidades, fecha_inicio=None, fecha_emision=None):
    """
    Objetivo: Calcular el presupuesto completo para las dos modalidades de contrato.
    No imprime nada ni modifica la base de datos: solo devuelve los numeros.
    Entrada: tratamientos - lista de tratamientos elegidos;
             cantidad_unidades - cuantos departamentos o casas se fumigan;
             fecha_inicio - datetime de la primera aplicacion; por defecto, hoy;
             fecha_emision - datetime en que se cotiza; por defecto, el momento actual.
    Salida: diccionario con todo el detalle del presupuesto.
    """
    if fecha_emision is None:
        fecha_emision = datetime.now()
    if fecha_inicio is None:
        fecha_inicio = fecha_emision

    subtotal_unidad = calcularSubtotal(tratamientos)
    puntual_unidad = calcular_precio_final(subtotal_unidad, "Puntual")
    trimestral_unidad = calcular_precio_final(subtotal_unidad, "Trimestral")

    return {
        "numero": fecha_emision.strftime("PRE-%Y%m%d-%H%M%S"),
        "fecha_emision": fecha_emision,
        "fecha_vencimiento": fecha_emision + timedelta(days=DIAS_VALIDEZ_PRESUPUESTO),
        "fecha_inicio": fecha_inicio,
        "tratamientos": tratamientos,
        "cantidad_unidades": cantidad_unidades,
        "subtotal_unidad": subtotal_unidad,
        "puntual_unidad": puntual_unidad,
        "puntual_total": puntual_unidad * cantidad_unidades,
        "trimestral_unidad": trimestral_unidad,
        "trimestral_total": trimestral_unidad * cantidad_unidades,
        "trimestral_por_aplicacion": trimestral_unidad / APLICACIONES_TRIMESTRAL,
        "cronograma": calcularCronograma(fecha_inicio, APLICACIONES_TRIMESTRAL),
    }


def mostrarPresupuesto(presupuesto):
    """
    Objetivo: Imprimir en pantalla un presupuesto ya calculado.
    Entrada: presupuesto - diccionario devuelto por armarPresupuesto.
    Salida: ninguno
    """
    unidades = presupuesto["cantidad_unidades"]

    print()
    print("=" * 66)
    print("                 PRESUPUESTO RAPIDO - BugBuster")
    print("=" * 66)
    print(f" Numero:        {presupuesto['numero']}")
    print(f" Emitido:       {presupuesto['fecha_emision'].strftime('%d/%m/%Y %H:%M')}")
    print(f" Valido hasta:  {presupuesto['fecha_vencimiento'].strftime('%d/%m/%Y')}"
          f"  ({DIAS_VALIDEZ_PRESUPUESTO} dias)")
    print(f" Inicio previsto: {presupuesto['fecha_inicio'].strftime('%d/%m/%Y')}")
    print("-" * 66)
    print(f" Tratamientos:  {', '.join(presupuesto['tratamientos'])}")
    print(f" Unidades:      {unidades}")
    print(f" Precio de lista por unidad: ${presupuesto['subtotal_unidad']:,.0f}")
    print("-" * 66)
    print(f" {'MODALIDAD':<22}{'POR UNIDAD':>13}{'TOTAL':>13}{'C/APLICACION':>16}")
    print("-" * 66)
    print(f" {'Puntual (1 visita)':<22}"
          f"{'$' + format(presupuesto['puntual_unidad'], ',.0f'):>13}"
          f"{'$' + format(presupuesto['puntual_total'], ',.0f'):>13}"
          f"{'$' + format(presupuesto['puntual_unidad'], ',.0f'):>16}")
    print(f" {'Trimestral (3 visitas)':<22}"
          f"{'$' + format(presupuesto['trimestral_unidad'], ',.0f'):>13}"
          f"{'$' + format(presupuesto['trimestral_total'], ',.0f'):>13}"
          f"{'$' + format(presupuesto['trimestral_por_aplicacion'], ',.0f'):>16}")
    print("-" * 66)

    ahorro = presupuesto["puntual_unidad"] - presupuesto["trimestral_por_aplicacion"]
    # round y no int: (1 - 0.90) * 100 da 9.999999999999998 en punto flotante,
    # y int() truncaria el descuento a 9%.
    descuento = round((1 - DESCUENTO_TRIMESTRAL) * 100)
    print(f" Con el trimestral cada aplicacion sale ${ahorro:,.0f} mas barata")
    print(f" ({descuento}% de descuento), pero se abonan {APLICACIONES_TRIMESTRAL} visitas.")

    print()
    print(" Cronograma estimado del trimestral:")
    numero_visita = 1
    for fecha in presupuesto["cronograma"]:
        print(f"   Aplicacion {numero_visita}: {fecha.strftime('%d/%m/%Y')}")
        numero_visita += 1

    print("=" * 66)
    print(" Cotizacion informativa: no queda registrada en el sistema.")
    print("=" * 66)


def pedirTratamientos():
    """
    Objetivo: Pedir al usuario los tratamientos a cotizar, sin permitir repetidos.
    Entrada: ninguna
    Salida: lista con los nombres de los tratamientos elegidos.
    """
    nombres = list(PRECIOS_TRATAMIENTOS.keys())
    elegidos = set()
    seguir = "S"

    while seguir == "S":
        print()
        print(" Tratamientos disponibles:")
        numero = 1
        for nombre in nombres:
            print(f"   [{numero}] {nombre:<12} ${PRECIOS_TRATAMIENTOS[nombre]:,.0f} por unidad")
            numero += 1

        opcion = input(" Seleccione un tratamiento (1-5): ")
        while not (opcion.isdigit() and menu_range(1, int(opcion), len(nombres))):
            print(" Opcion invalida. Ingrese un numero del 1 al 5.")
            opcion = input(" Seleccione un tratamiento (1-5): ")

        tratamiento = nombres[int(opcion) - 1]

        if tratamiento in elegidos:
            print(f" {tratamiento} ya estaba en el presupuesto, no se cobra dos veces.")
        else:
            elegidos.add(tratamiento)
            print(f" Agregado: {tratamiento}")

        if tratamiento == "Todos":
            print(" El tratamiento 'Todos' ya cubre a los demas.")
            seguir = "N"
        else:
            seguir = input(" Desea agregar otro tratamiento? (S/N): ").upper()
            while seguir != "S" and seguir != "N":
                print(" Opcion invalida. Ingrese S o N.")
                seguir = input(" Desea agregar otro tratamiento? (S/N): ").upper()

    return list(filter(lambda nombre: nombre in elegidos, nombres))


def pedirFechaInicio():
    """
    Objetivo: Pedir la fecha de la primera aplicacion, con la fecha de hoy por defecto.
    Entrada: ninguna
    Salida: un datetime con la fecha elegida.
    """
    ingreso = input(" Fecha de la primera aplicacion (DD/MM/AAAA) o ENTER para hoy: ").strip()

    while ingreso != "":
        try:
            return datetime.strptime(ingreso, "%d/%m/%Y")
        except ValueError:
            print(" Formato invalido. Use DD/MM/AAAA, por ejemplo 25/12/2026.")
            ingreso = input(" Fecha de la primera aplicacion (DD/MM/AAAA) o ENTER para hoy: ").strip()

    return datetime.now()


def generarPresupuesto():
    """
    Objetivo: Cotizar un servicio al instante comparando las dos modalidades de contrato,
    sin registrar al cliente ni guardar nada en el archivo.
    Entrada: ninguna
    Salida: ninguno
    """
    print()
    print("=" * 66)
    print("                 NUEVO PRESUPUESTO RAPIDO")
    print("=" * 66)

    unidades = input(" Cantidad de unidades a fumigar: ")
    while not (unidades.isdigit() and int(unidades) > 0):
        print(" Ingrese un numero entero mayor a 0.")
        unidades = input(" Cantidad de unidades a fumigar: ")
    unidades = int(unidades)

    tratamientos = pedirTratamientos()
    fecha_inicio = pedirFechaInicio()

    presupuesto = armarPresupuesto(tratamientos, unidades, fecha_inicio)
    mostrarPresupuesto(presupuesto)




def eliminar_registros_duplicados(baseDeDatos):
    """
    Objetivo: Buscar registros con la misma dirección exacta (Calle y Depto) 
    y eliminar las versiones más antiguas, conservando solo el último servicio.
    Aplica: Conjuntos (set), Tuplas y Manejo de Excepciones.
    """
    if len(baseDeDatos) == 0:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                 BASE DE DATOS VACÍA                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  No hay registros cargados para analizar.                ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return

    direcciones_vistas = set()
    base_limpia = []
    duplicados_encontrados = 0

    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║           LIMPIEZA DE REGISTROS DUPLICADOS               ║")
    print("╠══════════════════════════════════════════════════════════╣")

    try:
        for cliente in reversed(baseDeDatos):
            
            calle = str(cliente.get("street", "")).strip().lower()
            dep = str(cliente.get("dep", "")).strip().lower()

            direccion_unica = (calle, dep)

            if direccion_unica not in direcciones_vistas:
                direcciones_vistas.add(direccion_unica)
                base_limpia.append(cliente)
            else:
                duplicados_encontrados += 1
                
                print(f"║ [X] Registro duplicado eliminado: {cliente.get('street')} (Dpto: {cliente.get('dep')})")

        base_limpia.reverse()
        baseDeDatos.clear()
        baseDeDatos.extend(base_limpia)

        print("╠══════════════════════════════════════════════════════════╣")
        if duplicados_encontrados == 0:
            print("║  [✓] La base de datos está limpia. No hay duplicados.    ║")
        else:
            print(f"║  [!] Limpieza finalizada. Eliminados: {duplicados_encontrados} registro(s).   ║")
        print("╚══════════════════════════════════════════════════════════╝")

    except Exception as e:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                  ERROR INESPERADO                        ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print(f"║  Detalle: {e}")
        print("╚══════════════════════════════════════════════════════════╝")