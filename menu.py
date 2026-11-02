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
    
    while True:
        menu_art()
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                    OPCIONES DEL SISTEMA                  ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  Bienvenido. Seleccione una opción del menú:             ║")
        print("║                                                          ║")
        print("║  [1] Registrar nuevo servicio                            ║")
        print("║  [2] Ver estadísticas del día                            ║")
        print("║  [3] Reporte de cobros (Máximo y Mínimo)                 ║")
        print("║  [4] Buscar cliente (barrio, calle o monto)              ║")
        print("║  [5] Ranking de clientes por facturación                 ║")
        print("║  [6] Salir del sistema                                   ║")
        print("║                                                          ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  [7] [PRUEBA] Cargar 5 departamentos de ejemplo          ║")
        print("╚══════════════════════════════════════════════════════════╝")
        menu_choice = input("OPCIÓN DE OPERADOR: ")
        if menu_choice.isdigit():
            choice = int(menu_choice)
            if validations.menu_range(1,choice,6):

                if choice == 1:
                    f.registrarClientes()
                if choice == 2:
                    f.verEstadisticas()        
                if choice == 3:
                    f.verExtremos()
                if choice == 4:
                    f.buscar_cliente()
                if choice == 5: 
                    f.client_ranking()     
                if choice == 6:
                    print("Cerrando el sistema. ¡Hasta la próxima!")
                    break
                
            else:
                print("╔══════════════════════════════════════════════════════════╗")
                print("║                    OPERADOR INCORRECTO                   ║")
                print("╠══════════════════════════════════════════════════════════╣")
                print("║  Debe ingresar una opción existente, intente nuevamente. ║")
                print("╚══════════════════════════════════════════════════════════╝")
        
        
        else:
                print("╔══════════════════════════════════════════════════════════╗")
                print("║                    OPERADOR INCORRECTO                   ║")
                print("╠══════════════════════════════════════════════════════════╣")
                print("║  Debe ingresar únicamente un número entero, intente      ║")
                print("║  nuevamente.                                             ║")
                print("╚══════════════════════════════════════════════════════════╝")