import sys
import menu

def configurar_salida():

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

def main():
    configurar_salida()
    menu.main_menu()

if __name__ == "__main__":
    main()