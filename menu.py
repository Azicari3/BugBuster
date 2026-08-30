import validations
import functions as f 
def menu_art(): 

    print(r"""
  ____              ____            _            
 | __ ) _   _  __ _| __ ) _   _ ___| |_ ___ _ __ 
 |  _ \| | | |/ _` |  _ \| | | / __| __/ _ \ '__|
 | |_) | |_| | (_| | |_) | |_| \__ \ ||  __/ |   
 |____/ \__,_|\__, |____/ \__,_|___/\__\___|_|   
              |___/                              
""")


def main_menu():
    print("----------------------------------")
    print("Bienvenido a BugBuster, seleccione una opcion de las siguientes")
    print("[1] Registrar nuevo servicio")
    print("[2] Ver estadísticas del día")
    print("[3] Reporte de cobros (Máximo y Mínimo)")
    print("[4] Buscar cliente (por barrio, calle o monto)")
    print("[5] Ranking de clientes por facturación ")
    print("[6] Salir del sistema")
    print("[7] [PRUEBA] Cargar 5 departamentos de ejemplo")
    menu_choice = int(input())
    while not validations.menu_range(menu_choice,1,7):
        print("Seleccione una opción existente porfavor")
        menu_choice = int(input())


    if menu_choice == 1:
        print()
    if menu_choice == 2:
        print()        
    if menu_choice == 3:
        print()
    if menu_choice == 4:
        print()
    if menu_choice == 5: 
        f.client_ranking()     
    if menu_choice == 6:
        print()
    if menu_choice == 7:
        print()