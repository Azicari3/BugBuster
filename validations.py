import re


alfabeto = (r"^[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ\s]+$")

menu_range = lambda a,b,c: a <= b <= c 
def validar_telefono(telefono):
    """
    Objetivo: Validar mediante Expresiones Regulares (RegEx) que el teléfono tenga el formato correcto.
    """
    patron = r"^\d{10}$"
    if re.match(patron, telefono):
        return True
    return False

def solo_letras(texto):
    """
    Objetivo: verificar que un texto tenga solo letras y espacios, y que no esté vacío.
    Entrada: texto (str).
    Salida: True si cumple, False si no.
    """
    if texto == "":
        return False
    for caracter in texto.lower():
        if caracter != " " and caracter not in alfabeto:
            return False
    return True
