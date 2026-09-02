import re

menu_range = lambda entrada, min_range, max_range: min_range <= entrada <= max_range

def validar_telefono(telefono):
    """
    Objetivo: Validar mediante Expresiones Regulares (RegEx) que el teléfono tenga el formato correcto.
    """
    patron = r"^\d{10}$"
    if re.match(patron, telefono):
        return True
    return False