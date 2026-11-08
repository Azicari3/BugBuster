import sys
import menu as m

# La consola de Windows usa cp1252 por defecto y no puede imprimir los recuadros
# del menu (los caracteres Unicode de dibujo de cajas). Sin esto, el programa
# corta con UnicodeEncodeError apenas muestra el menu principal.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

m.main_menu()
