import menu as m
import time as t
from functools import reduce
from validations import menu_range
from validations import validar_telefono
from validations import alfabeto
from validations import solo_letras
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

def registrarClientes():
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

    


    


  




def buscar_cliente():
    """
    Objetivo: Buscar un cliente por calle/piso/dpto, barrio, monto exacto o teléfono, con opción de agregar servicios.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """

    try:
        with open("client_db.json", "r", encoding="utf-8") as archivo:
            contenido = json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        print()

    if len(contenido) == 0:
        print()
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