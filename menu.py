import validations
import functions as f 

def menu_art(): 
    print(r"""
  ____            ____            _            
 | __ ) _   _  __| __ ) _   _ ___| |_ ___ _ __ 
 |  _ \| | | |/ _` |  _ \| | | / __| __/ _ \ '__|
 | |_) | |_| | (_| | |_) | |_| \__ \ ||  __/ |   
 |____/ \__,_|\__, |____/ \__,_|___/\__\___|_|   
              |___/                              
""")


def main_menu(baseDeDatos):
    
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
        print("║  [6] Limpiar registros duplicados (Mantenimiento)        ║")
        print("║  [7] Salir del sistema                                   ║")
        print("║                                                          ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  [8] [PRUEBA] Cargar 5 departamentos de ejemplo          ║")
        print("╚══════════════════════════════════════════════════════════╝")
        
        menu_choice = input("OPCIÓN DE OPERADOR: ")
        
        if menu_choice.isdigit():
            choice = int(menu_choice)
            
            # Se ajustó la validación para permitir opciones del 1 al 8
            if validations.menu_range(1, choice, 8):

                if choice == 1:
                    f.registrarClientes(baseDeDatos)
                elif choice == 2:
                    f.verEstadisticas(baseDeDatos)        
                elif choice == 3:
                    f.verExtremos(baseDeDatos)
                elif choice == 4:
                    f.buscar_cliente(baseDeDatos)
                elif choice == 5: 
                    f.client_ranking(baseDeDatos)     
                elif choice == 6:
                    f.eliminar_registros_duplicados(baseDeDatos)
                elif choice == 7:
                    print("Cerrando el sistema. ¡Hasta la próxima!")
                    break
                elif choice == 8:
                    # En caso de que tengan implementada la carga de prueba
                    pass
                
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