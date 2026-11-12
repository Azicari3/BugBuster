import re

PATRON_TEXTO = r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+(?:[\s'-][a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+)*"
PATRON_CALLE = r".*[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ].*"

def menu_range(minimo, valor, maximo):
    return minimo <= valor <= maximo

def validar_telefono(telefono):
    telefono = telefono.strip()
    return re.fullmatch(r"\d{10}", telefono) is not None

def solo_letras(texto):
    texto = texto.strip()
    if not texto:
        return False
    return re.fullmatch(PATRON_TEXTO, texto) is not None

def validar_calle(calle):
    calle = calle.strip()
    if not calle:
        return False
    return re.fullmatch(PATRON_CALLE, calle) is not None
