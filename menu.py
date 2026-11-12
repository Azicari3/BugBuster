import functions as f
from validations import menu_range

def menu_art(): 

    print(r"""
 ____           ____            _             
| __ ) _   _  __ ঈদের _   _ ___| |_ ___ _ __ 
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
        print("║  [2] Ver estadísticas                                    ║")
        print("║  [3] Reporte de cobros (Máximo y Mínimo)                 ║")
        print("║  [4] Buscar cliente (barrio, calle o monto)              ║")
        print("║  [5] Ranking de clientes por facturación                 ║")
        print("║  [6] Alerta de vencimiento de tratamientos               ║")
        print("║  [7] Generar presupuesto rápido                          ║")
        print("║  [8] Ver historial de servicios                          ║")
        print("║  [9] Salir del sistema                                   ║")
        print("║                                                          ║") 
        print("╚══════════════════════════════════════════════════════════╝")
        menu_choice = input("OPCIÓN DE OPERADOR: ")
        
        if menu_choice.isdigit():
            choice = int(menu_choice)

            
            if menu_range(1, choice, 9):

                if choice == 1:
                    f.registrarClientes()
                elif choice == 2:
                    f.verEstadisticas()        
                elif choice == 3:
                    f.verExtremos()
                elif choice == 4:
                    f.buscar_cliente()
                elif choice == 5: 
                    f.client_ranking()     
                elif choice == 6:
                    f.alerta_tratamientos_a_vencer()     
                elif choice == 7:
                    f.generarPresupuesto()
                elif choice == 8:
                    f.leer_historial_txt()
                elif choice == 9:
                    print("Cerrando el sistema. Hasta la proxima.")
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
