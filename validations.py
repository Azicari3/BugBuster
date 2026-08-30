import re
menu_range = lambda input, min_range, max_range: min_range <= input <= max_range #Validar el input  del usuario para verificar que la opción este dentro del rango permitdo

def validar_telefono(telefono):
    """
    Objetivo: Validar mediante Expresiones Regulares (RegEx) que el teléfono tenga el formato correcto.
    """
    patron = r"^\d{10}$"
    if re.match(patron, telefono):
        return True
    return False