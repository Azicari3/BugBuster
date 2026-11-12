import json
import os
from datetime import datetime, timedelta
from functools import reduce

from validations import menu_range, solo_letras, validar_calle, validar_telefono

DIRECTORIO_PROYECTO = os.path.dirname(os.path.abspath(__file__))
RUTA_BASE = os.path.join(DIRECTORIO_PROYECTO, "client_db.json")
RUTA_HISTORIAL = os.path.join(DIRECTORIO_PROYECTO, "historial.txt")

APLICACIONES_TRIMESTRAL = 3
DESCUENTO_TRIMESTRAL = 0.90

PRECIOS_TRATAMIENTOS = {
    "Roedores": 10000,
    "Cucarachas": 12000,
    "Hormigas": 11000,
    "Generales": 20000,
    "Todos": 30000,
}

DIAS_VALIDEZ_PRESUPUESTO = 7
DIAS_ENTRE_APLICACIONES = 30

# ==========================================================================
#  PERSISTENCIA JSON
# ==========================================================================

def cargar_base():
    """
    Objetivo: Leer client_db.json de forma segura.
    Salida: lista de clientes; [] si el archivo no existe; None si no se pudo leer.
    """
    try:
        with open(RUTA_BASE, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, list):
            raise ValueError("client_db.json debe contener una lista.")

        return datos

    except FileNotFoundError:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   AVISO DEL SISTEMA                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║ No se encontro client_db.json. Se creara uno nuevo.      ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return []

    except json.JSONDecodeError as error:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   ERROR DE LECTURA                       ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║ client_db.json contiene JSON invalido.                   ║")
        print(f"║ Detalle: {error}")
        print("╚══════════════════════════════════════════════════════════╝")
        return None

    except (OSError, ValueError) as error:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   ERROR DE SISTEMA                       ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print(f"║ No se pudo cargar la base: {error}")
        print("╚══════════════════════════════════════════════════════════╝")
        return None


def guardar_base(datos):
    """
    Objetivo: Guardar la lista de clientes en client_db.json.
    Salida: True si se guardo correctamente, False en caso contrario.
    """
    if not isinstance(datos, list):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   ERROR INTERNO                          ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║ Los datos a guardar deben ser una lista.                 ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return False

    try:
        with open(RUTA_BASE, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        return True

    except OSError as error:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   ERROR DE ESCRITURA                     ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print(f"║ No se pudo guardar client_db.json: {error}")
        print("╚══════════════════════════════════════════════════════════╝")
        return False
    
def mostrar_error_programa():
    """Objetivo: Mostrar el cuadro de error general cuando falla la lectura de la base."""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║   |||||||||||||||||ERROR DE PROGRAMA |||||||||||||||||   ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  No se pudo leer la base de datos de clientes.           ║")
    print("║  Revise el archivo client_db.json o pongase en contacto  ║")
    print("║  con su soporte tecnico.                                 ║")
    print("╚══════════════════════════════════════════════════════════╝")    

# ==========================================================================
#  RANKING
# ==========================================================================

def client_ranking():
    """
    Objetivo: Ordenar los registros de mayor a menor por precio acumulado y mostrar el ranking.
    Entrada: ninguna (lee client_db.json).
    Salida: ninguno
    """
    lista = cargar_base()
    if lista is None:
        mostrar_error_programa()
        return

    if len(lista) == 0:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║              NO HAY REGISTROS DE CLIENTES                ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return

    ranking = sorted(lista, key=lambda cliente: cliente["charge"], reverse=True)

    print()
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║                  RANKING POR FACTURACIÓN                      ║")
    print("╠═══════════════════════════════════════════════════════════════╣")
    for puesto, cliente in enumerate(ranking, start=1):
        print(f"║ {puesto:<3}| {cliente['name']:<20}| ARS$ {cliente['charge']:>10,.2f}")
    print("╚═══════════════════════════════════════════════════════════════╝")

# ==========================================================================
#  PRECIO, FECHA Y TRATAMIENTOS
# ==========================================================================
def calcular_precio_final(precio_base, contrato):
    """
    Objetivo: Retornar el precio modificado segun el tipo de contrato.
    El contrato Trimestral cubre 3 aplicaciones y tiene 10% de descuento;
    el Puntual es una sola aplicacion sin descuento.
    """
    if precio_base < 0:
        raise ValueError("El precio base no puede ser negativo.")

    if contrato == "Trimestral":
        return precio_base * APLICACIONES_TRIMESTRAL * DESCUENTO_TRIMESTRAL

    if contrato == "Puntual":
        return precio_base

    raise ValueError("El tipo de contrato no es valido.")


def pedir_fecha_inicio():
    """
    Objetivo: Pedir una fecha de inicio valida con formato DD/MM/AAAA.
    Salida: la fecha como texto DD/MM/AAAA.
    """
    while True:
        fecha_texto = input("║ Fecha de inicio (DD/MM/AAAA): ").strip()

        try:
            fecha = datetime.strptime(fecha_texto, "%d/%m/%Y")
            return fecha.strftime("%d/%m/%Y")
        except ValueError:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Use DD/MM/AAAA e ingrese una fecha existente.           ║")
            print("╚══════════════════════════════════════════════════════════╝")


def seleccionar_tratamientos():
    """
    Objetivo: Elegir tratamientos sin repetidos. 'Todos' es excluyente con el resto.
    Salida: lista con los nombres de los tratamientos elegidos.
    """
    nombres = list(PRECIOS_TRATAMIENTOS.keys())
    elegidos = set()

    while True:
        print()
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                 SELECCIONE TRATAMIENTO                   ║")
        print("╠══════════════════════════════════════════════════════════╣")
        for numero, nombre in enumerate(nombres, start=1):
            print(f"║ [{numero}] {nombre:<12} ${PRECIOS_TRATAMIENTOS[nombre]:,.0f} por unidad")
        print("╚══════════════════════════════════════════════════════════╝")

        opcion = input("║ OPCIÓN DE OPERADOR (1-5): ").strip()

        if not opcion.isdigit():
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Debe ingresar un número.                                ║")
            print("╚══════════════════════════════════════════════════════════╝")
            continue

        numero_opcion = int(opcion)

        if not menu_range(1, numero_opcion, len(nombres)):
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Opción fuera de rango.                                  ║")
            print("╚══════════════════════════════════════════════════════════╝")
            continue

        tratamiento = nombres[numero_opcion - 1]

        if tratamiento == "Todos":
            elegidos.clear()
            elegidos.add("Todos")
            print("╔══════════════════════════════════════════════════════════╗")
            print("║  'Todos' reemplazó las selecciones anteriores.           ║")
            print("╚══════════════════════════════════════════════════════════╝")
            break

        if "Todos" in elegidos:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║  No se puede combinar individuales con 'Todos'.          ║")
            print("╚══════════════════════════════════════════════════════════╝")
            break

        if tratamiento in elegidos:
            print(f"║ {tratamiento} ya estaba seleccionado.")
        else:
            elegidos.add(tratamiento)

        continuar = input("║ ¿Desea agregar otro tratamiento? (S/N): ").strip().upper()
        while continuar not in ("S", "N"):
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Ingrese S o N.                                          ║")
            print("╚══════════════════════════════════════════════════════════╝")
            continuar = input("║ ¿Desea agregar otro tratamiento? (S/N): ").strip().upper()

        if continuar == "N":
            break

    return [nombre for nombre in nombres if nombre in elegidos]


# ==========================================================================
#  HISTORIAL EN ARCHIVO DE TEXTO
# ==========================================================================

def guardar_historial_txt(cliente, tratamiento, monto):
    """
    Objetivo: Agregar una linea al final de historial.txt.
    Formato: fecha | telefono | nombre | tratamiento | monto
    Salida: True si se escribio correctamente, False en caso contrario.
    """
    linea = (
        f"{cliente.get('date', '')} | "
        f"{cliente.get('number', '')} | "
        f"{cliente.get('name', 'Sin nombre')} | "
        f"{tratamiento} | {monto:.2f}\n"
    )

    try:
        with open(RUTA_HISTORIAL, "a", encoding="utf-8") as archivo:
            archivo.write(linea)
        return True
    except OSError as error:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   ERROR DE ESCRITURA                     ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print(f"║ No se pudo escribir historial.txt: {error}")
        print("╚══════════════════════════════════════════════════════════╝")
        return False


def leer_historial_txt():
    """
    Objetivo: Leer historial.txt, mostrar los servicios y un resumen
    (facturacion, tratamientos unicos y cantidad por tratamiento).
    """
    try:
        with open(RUTA_HISTORIAL, "r", encoding="utf-8") as archivo:
            lineas = [linea.strip() for linea in archivo if linea.strip()]
    except FileNotFoundError:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║  Todavía no existe historial.txt.                        ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return
    except OSError as error:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                   ERROR DE LECTURA                       ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print(f"║ No se pudo leer historial.txt: {error}")
        print("╚══════════════════════════════════════════════════════════╝")
        return

    if not lineas:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║  El historial está vacío.                                ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return

    total_facturado = 0.0
    tratamientos_unicos = set()
    cantidad_por_tratamiento = {}
    registros_validos = 0

    print()
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║                   HISTORIAL DE SERVICIOS                      ║")
    print("╠═══════════════════════════════════════════════════════════════╣")

    for numero, linea in enumerate(lineas, start=1):
        partes = [parte.strip() for parte in linea.split("|")]

        if len(partes) != 5:
            print(f"║ Linea {numero} ignorada: formato invalido.")
            continue

        fecha, telefono, cliente, tratamiento, monto_texto = partes

        try:
            monto = float(monto_texto)
        except ValueError:
            print(f"║ Linea {numero} ignorada: monto invalido.")
            continue

        registro = (fecha, telefono, cliente, tratamiento, monto)
        registros_validos += 1
        total_facturado += monto
        tratamientos_unicos.add(tratamiento)
        cantidad_por_tratamiento[tratamiento] = (
            cantidad_por_tratamiento.get(tratamiento, 0) + 1
        )

        print(
            f"║ {numero:02d}. {registro[0]} | {registro[2]:^15} | "
            f"{registro[3]:^10} | ${registro[4]:,.2f}"
        )

    print("╠═══════════════════════════════════════════════════════════════╣")
    print(f"║ Servicios validos: {registros_validos:<41}║")
    print(f"║ Facturacion historica: ${total_facturado:<35,.2f}║")
    print(f"║ Tratamientos unicos: {', '.join(sorted(tratamientos_unicos)):<39}║")

    for tratamiento, cantidad in sorted(cantidad_por_tratamiento.items()):
        print(f"║  - {tratamiento:<15}: {cantidad:<37}║")
        
    print("╚═══════════════════════════════════════════════════════════════╝")


# ==========================================================================
#  REGISTRO DE CLIENTES
# ==========================================================================

def registrarClientes():
    """
    Objetivo: Solicitar datos, calcular costo y agregar un unico registro a la base de datos
    y una linea por tratamiento al historial de texto.
    """
    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║                    REGISTRO DE CLIENTE                   ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  Llene los datos a continuación.                         ║")
    print("╚══════════════════════════════════════════════════════════╝")

    telefono = input("║ Teléfono del cliente: ").strip()
    while not validar_telefono(telefono):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  El telefono debe contener exactamente 10 digitos.       ║")
        print("╚══════════════════════════════════════════════════════════╝")
        telefono = input("║ Teléfono del cliente: ").strip()

    nombre = input("║ Nombre y apellido o razon social: ").strip()
    while not solo_letras(nombre):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  El nombre es obligatorio y solo puede contener letras.  ║")
        print("╚══════════════════════════════════════════════════════════╝")
        nombre = input("║ Nombre y apellido o razon social: ").strip()

    barrio = input("║ Barrio: ").strip()
    while not solo_letras(barrio):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  El barrio es obligatorio y solo puede contener letras.  ║")
        print("╚══════════════════════════════════════════════════════════╝")
        barrio = input("║ Barrio: ").strip()

    calle = input("║ Calle: ").strip()
    while not validar_calle(calle):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  La calle debe contener al menos una letra.              ║")
        print("╚══════════════════════════════════════════════════════════╝")
        calle = input("║ Calle: ").strip()

    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║                  TIPO DE DOMICILIO                       ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  [1] Casa                                                ║")
    print("║  [2] Departamento / Propiedad Horizontal                 ║")
    print("╚══════════════════════════════════════════════════════════╝")
    tipo_domicilio = input("║ OPCIÓN DE OPERADOR: ").strip()
    while tipo_domicilio not in ("1", "2"):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Seleccione 1 o 2.                                       ║")
        print("╚══════════════════════════════════════════════════════════╝")
        tipo_domicilio = input("║ OPCIÓN DE OPERADOR: ").strip()

    departamentos = []

    if tipo_domicilio == "2":
        print()
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                 DATOS DEL DEPARTAMENTO                   ║")
        print("╠══════════════════════════════════════════════════════════╣")
        cantidad_texto = input("║ Cantidad de departamentos: ").strip()
        while not cantidad_texto.isdigit() or int(cantidad_texto) <= 0:
            print("╔══════════════════════════════════════════════════════════╗")
            print("║                    FORMATO INVÁLIDO                      ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Ingrese un entero mayor a cero.                         ║")
            print("╚══════════════════════════════════════════════════════════╝")
            cantidad_texto = input("║ Cantidad de departamentos: ").strip()

        for numero in range(1, int(cantidad_texto) + 1):
            print()
            print("╔══════════════════════════════════════════════════════════╗")
            print(f"             ---DEPARTAMENTO {numero} DE {cantidad_texto} ---              ")
            print("╠══════════════════════════════════════════════════════════╣")
            piso = input(f"║ Piso del departamento {numero}: ").strip().upper()
            while not piso:
                print("║ El piso no puede estar vacio                           ║")
                piso = input(f"║ Piso del departamento {numero}: ").strip().upper()

            departamento = input(
                f"║ Identificacion del departamento {numero}: "
            ).strip().upper()
            while not departamento:
                print("║ El departamento no puede estar vacio                   ║")
                departamento = input(
                    f"║ Identificacion del departamento {numero}: "
                ).strip().upper()

            # Se agrega solo despues de validar ambas entradas.
            departamentos.append(f"{piso}-{departamento}")

        cantidad_unidades = len(departamentos)
    else:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║           ║║║║║║║  SELECCIONASTE CASA  ║║║║║║║║          ║")
        print("╠══════════════════════════════════════════════════════════╣")
        departamentos = ["Casa"]
        cantidad_unidades = 1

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
    opcion_contrato = input("║ OPCIÓN DE OPERADOR: ").strip()
    while opcion_contrato not in ("1", "2"):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    FORMATO INVÁLIDO                      ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Seleccione 1 o 2.                                       ║")
        print("╚══════════════════════════════════════════════════════════╝")
        opcion_contrato = input("║ OPCIÓN DE OPERADOR: ").strip()

    contrato = "Trimestral" if opcion_contrato == "1" else "Puntual"
    fecha_inicio = pedir_fecha_inicio()
    tratamientos = seleccionar_tratamientos()

    subtotal_unidad = sum(
        PRECIOS_TRATAMIENTOS[tratamiento]
        for tratamiento in tratamientos
    )
    subtotal_general = subtotal_unidad * cantidad_unidades
    precio_final = calcular_precio_final(subtotal_general, contrato)

    cliente = {
        "name": nombre.title(),
        "number": telefono,
        "town": barrio.title(),
        "street": calle.title(),
        "dep": departamentos,
        "contract": contrato,
        "service": tratamientos,
        "type": "Si" if precio_final >= 25000 else "No",
        "charge": precio_final,
        "date": fecha_inicio,
    }

    clientes = cargar_base()
    if clientes is None:
        print("╔══════════════════════════════════════════════════════════╗")
        print("║  Registro cancelado porque no se pudo leer la base.      ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return

    
    clientes.append(cliente)

    if not guardar_base(clientes):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║  No se pudo completar el registro.                       ║")
        print("╚══════════════════════════════════════════════════════════╝")
        return

    for tratamiento in tratamientos:
        monto = PRECIOS_TRATAMIENTOS[tratamiento] * cantidad_unidades
        monto = calcular_precio_final(monto, contrato)
        guardar_historial_txt(cliente, tratamiento, monto)

    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║        ////// TRATAMIENTO REGISTRADO CORRECTAMENTE //////    ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print(f"║ -A nombre de: {cliente['name']:<43}║")
    print(f"║ -Teléfono: {cliente['number']:<46}║")
    print(f"║ -Barrio: {cliente['town']:<48}║")
    print(f"║ -Calle: {cliente['street']:<49}║")
    print(f"║ -Dpto: {str(cliente['dep']):<50}║")
    print(f"║ -Contrato: {cliente['contract']:<46}║")
    print(f"║ -Tratamientos: {', '.join(cliente['service']):<42}║")
    print(f"║ -Fecha : {cliente['date']:<48}║")
    print(f"║ -Premium: {cliente['type']:<47}║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print(f"║ PRECIO FINAL: ARS$ {precio_final:<40,.2f}║")
    print("╚══════════════════════════════════════════════════════════════╝")


# ==========================================================================
#  BUSQUEDA DE CLIENTES
# ==========================================================================



def buscar_cliente():
    """
    Objetivo: Buscar un cliente por calle/piso/dpto, barrio, monto exacto o teléfono, con opción de agregar servicios.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """

    try:
        with open("client_db.json", "r", encoding="utf-8") as archivo:
            
            contenido = json.load(archivo)

            
        
        if len(contenido) == 0:
            print()
            print("╔══════════════════════════════════════════════════════════╗")
            print("║              NO HAY REGISTROS DE CLIENTES                ║")
            print("╚══════════════════════════════════════════════════════════╝")
            
            m.main_menu()
    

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
                    print(f"║ -Fecha: {cliente['date']}")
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
                    print(f"║ -Fecha: {cliente['date']}")
                    print(f"║ -Premium: {cliente['type']}")
                    print("╠══════════════════════════════════════════════════════════════╣")
                    print(f"║ PRECIO FINAL: ARS$ {cliente['charge']}")
                    print("╚══════════════════════════════════════════════════════════════╝")
                    encontrados += 1

            if encontrados == 0:
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║                 NO SE ENCONTRARON CLIENTES                   ║")
                print("╠══════════════════════════════════════════════════════════════╣")
                    
            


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
                    print(f"║ -Fecha: {cliente['date']}")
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
                        print(f"║ -Fecha: {cliente['date']}")
                        print(f"║ -Premium: {cliente['type']}")
                        print("╠══════════════════════════════════════════════════════════════╣")
                        print(f"║ PRECIO FINAL: ARS$ {cliente['charge']}")
                        print("╚══════════════════════════════════════════════════════════════╝")
                        encontrados += 1
        
                if encontrados == 0:
                    print("╔══════════════════════════════════════════════════════════════╗")
                    print("║                 NO SE ENCONTRARON CLIENTES                   ║")
                    print("╠══════════════════════════════════════════════════════════════╣")
    except (FileNotFoundError, json.JSONDecodeError):
        print("╔══════════════════════════════════════════════════════════╗")
        print("║   |||||||||||||||||ERROR DE PROGRAMA |||||||||||||||||   ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Se detectó una corrupción en los archivos del programa. ║")          
        print("║  Porfavor reinstale el programa o pongase en contacto    ║")
        print("║  con su soporte técnico.                                 ║")
        print("╠══════════════════════════════════════════════════════════╣")
        m.main_menu()
            





def verEstadisticas():
    """
    Objetivo: Mostrar los totales y promedios cobrados en el día, con el desglose por tipo de contrato y por clientes Premium.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """
    
    cobros_totales = []
    premiun_count = 0
    premiun_charges = 0
    try:
        with open("client_db.json", "r", encoding="utf-8") as archivo:              
            contenido = json.load(archivo)

        if len(contenido) == 0:
            print("No hay clientes registrados.")
            return

        print("╔═══════════════════════════════════════════════════════════════════════╗")
        print("║                   COBROS REGISTRADOS                                  ║") 
        print("╠═══════════════════════════════════════════════════════════════════════╣")
        
        for cliente in contenido:
            print(f"║ {cliente['charge']}  ||| {cliente['name']} ||| {cliente['date']}               ")
            print("╠═══════════════════════════════════════════════════════════════════════╣")
            cobros_totales.append(cliente['charge'])
            if cliente['type'] == "Si":
                premiun_count += 1
                premiun_charges += cliente['charge']
        resultado_cobros = reduce((lambda a,b: a+b), cobros_totales, 0)
        print("╔═══════════════════════════════════════════════════════════════════════╗")
        print(f"║   GANANCIAS TOTALES: ${resultado_cobros}                              ")
        print("╠═══════════════════════════════════════════════════════════════════════╣")

        promedio = lambda: resultado_cobros / len(cobros_totales)
        
        print(f"║   PROMEDIO DE GANANCIA: ${promedio()}                              ")
        print("╠═══════════════════════════════════════════════════════════════════════╣")    
        print(f"║   FACTURACIONES PREMIUN: {premiun_count} == {premiun_charges}                            ")
        print("╠═══════════════════════════════════════════════════════════════════════╣")  

    except (FileNotFoundError, json.JSONDecodeError):
            print("╔══════════════════════════════════════════════════════════╗")
            print("║   |||||||||||||||||ERROR DE PROGRAMA |||||||||||||||||   ║")
            print("╠══════════════════════════════════════════════════════════╣")
            print("║  Se detectó una corrupción en los archivos del programa. ║")          
            print("║  Porfavor reinstale el programa o pongase en contacto    ║")
            print("║  con su soporte técnico.                                 ║")
            print("╠══════════════════════════════════════════════════════════╣")
            m.main_menu()





    






def mostrarDirecciones(registros):
    """
    Objetivo: Mostrar la dirección y el contrato de cada registro de una lista.
    Entrada: registros — lista de registros a mostrar.
    Salida: ninguno
    """
    for registro in registros:
        print(f"    {registro['calle']} | Piso {registro['piso']} | Dpto {registro['dpto']} | Barrio: {registro['barrio']} | Contrato: {registro['contrato']}")

def verExtremos():
    """
    Objetivo: Mostrar el mayor y el menor cobro del día junto con todos los departamentos que alcanzaron esos importes.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
    Salida: ninguno
    """
    try:
        with open("client_db.json", "r", encoding="utf-8") as archivo:
            
            contenido = json.load(archivo)

        if len(contenido) == 0:
            print("No hay clientes registrados.")
            return

        facturaciones= []
        for cliente in contenido:
            facturaciones.append(cliente['charge'])
        minimo = min(facturaciones)  
        maximo= max(facturaciones)   

        print("╔═══════════════════════════════════════════════════════════════════════════════════════╗")
        print("║                   COBROS REGISTRADOS                                                  ║") 
        print("╠═══════════════════════════════════════════════════════════════════════════════════════╣")
        print("╠═══════════════════════════════════════════════════════════════════════════════════════╣")    
        print(f"║   MAYOR FACTURACIÓN: $ {maximo}         ║║║   MENOR FACTURACIÓN:$ {minimo}            ")
        print("╠═══════════════════════════════════════════════════════════════════════════════════════╣")  

    except(FileNotFoundError, json.JSONDecodeError):
        print()
        print("╔══════════════════════════════════════════════════════════╗")
        print("║   |||||||||||||||||ERROR DE PROGRAMA |||||||||||||||||   ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Se detectó una corrupción en los archivos del programa. ║")          
        print("║  Porfavor reinstale el programa o pongase en contacto    ║")
        print("║  con su soporte técnico.                                 ║")
        print("╠══════════════════════════════════════════════════════════╣")
        m.main_menu()
    

def obtener_lista_vencimientos(contenido, fecha_consulta=None):
    """
    Objetivo: armar la lista de clientes cuyo servicio está vencido.
    Entrada: contenido (list de dict), fecha_consulta (datetime, opcional).
    Salida: tupla (alertas, telefonos_unicos).
    """
    if fecha_consulta is None:
        fecha_consulta = datetime.now()

    alertas = []
    telefonos_unicos = set()

    for cliente in contenido:
        fecha_str = cliente.get("date", "01/08/2026")

        try:
            fecha_dt = datetime.strptime(fecha_str, "%d/%m/%Y")
        except ValueError:
            fecha_dt = datetime.now()

        dias_transcurridos = (fecha_consulta - fecha_dt).days
        limite_dias = 90 if cliente.get("contract") == "Trimestral" else 30

        if dias_transcurridos >= limite_dias:
            registro_alerta = (
                cliente.get("number"),
                f"{cliente.get('street')} ({cliente.get('town')})",
                cliente.get("contract"),
                fecha_str,
                dias_transcurridos
            )
            alertas.append(registro_alerta)
            telefonos_unicos.add(cliente.get("number"))

    return alertas, telefonos_unicos



def alerta_tratamientos_a_vencer():
    """
    Objetivo: mostrar los clientes con servicios vencidos a la fecha de hoy.
    Entrada: ninguna (lee client_db.json).
    Salida: ninguna (imprime la tabla).
    """
    try:
        with open("client_db.json", "r", encoding="utf-8") as archivo:
            contenido = json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No se pudo leer el archivo de clientes.")
        return

    if len(contenido) == 0:
        print("No hay clientes registrados.")
        return

    fecha_consulta = datetime.now()

    alertas, telefonos = obtener_lista_vencimientos(contenido, fecha_consulta)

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
    return sum(precios)





def armarPresupuesto(tratamientos, cantidad_unidades):
    """
    Objetivo: Calcular el presupuesto completo para las dos modalidades de contrato.
    No imprime nada ni modifica la base de datos: solo devuelve los numeros.
    Entrada: tratamientos - lista de tratamientos elegidos;
             cantidad_unidades - cuantos departamentos o casas se fumigan.
    Salida: diccionario con todo el detalle del presupuesto.
    """
    fecha_emision = datetime.now()

    subtotal_unidad = calcularSubtotal(tratamientos)
    puntual_unidad = calcular_precio_final(subtotal_unidad, "Puntual")
    trimestral_unidad = calcular_precio_final(subtotal_unidad, "Trimestral")

    return {
        "numero": fecha_emision.strftime("PRE-%Y%m%d-%H%M%S"),
        "fecha_emision": fecha_emision,
        "fecha_vencimiento": fecha_emision + timedelta(days=DIAS_VALIDEZ_PRESUPUESTO),
        "tratamientos": tratamientos,
        "cantidad_unidades": cantidad_unidades,
        "subtotal_unidad": subtotal_unidad,
        "puntual_unidad": puntual_unidad,
        "puntual_total": puntual_unidad * cantidad_unidades,
        "trimestral_unidad": trimestral_unidad,
        "trimestral_total": trimestral_unidad * cantidad_unidades,
        "trimestral_por_aplicacion": trimestral_unidad / APLICACIONES_TRIMESTRAL,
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
  

    presupuesto = armarPresupuesto(tratamientos, unidades)
    mostrarPresupuesto(presupuesto)




