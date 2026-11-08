import validations
import functions as f 
import json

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
    
    baseDeDatos = []
    # Cargar base de datos existente al iniciar el programa
    try:
        with open("client_db.json", "r", encoding="utf-8") as archivo:
            baseDeDatos = json.load(archivo)
    except Exception:
        pass # Si el archivo no existe, arranca con una base de datos vacía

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
        print("║  [6] Alerta de vencimiento de tratamientos               ║")
        print("║  [7] Generar presupuesto rápido                          ║")
        print("║  [8] Eliminar registros duplicados                       ║") # <-- TU NUEVA OPCIÓN
        print("║  [9] Salir del sistema                                   ║") # <-- Movido al 9
        print("║                                                          ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  [10] [PRUEBA] Cargar 5 departamentos de ejemplo         ║") # <-- Movido al 10
        print("╚══════════════════════════════════════════════════════════╝")
        menu_choice = input("OPCIÓN DE OPERADOR: ")
        
        if menu_choice.isdigit():
            choice = int(menu_choice)

            # Actualizamos el rango del menú de 1 a 10
            if validations.menu_range(1, choice, 10):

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
                    f.alerta_tratamientos_a_vencer(baseDeDatos)     
                elif choice == 7:
                    f.generarPresupuesto()
                elif choice == 8:
                    f.eliminar_registros_duplicados(baseDeDatos) # <-- LLAMADA A TU FUNCIÓN
                elif choice == 9:
                    print("Cerrando el sistema. ¡Hasta la próxima!")
                    break
                elif choice == 10: # <-- Movido al 10
                    baseDeDatos.append({"telefono": "1111111111", "barrio": "Palermo", "calle": "Thames 1234", "piso": "3", "dpto": ["A"], "contrato": "Trimestral", "tratamientos": ["Roedores"], "total": 27000.0, "premium": "Si", "fecha_servicio": "01/08/2026"})
                    baseDeDatos.append({"telefono": "2222222222", "barrio": "Belgrano", "calle": "Cabildo 500", "piso": "2", "dpto": ["B"], "contrato": "Puntual", "tratamientos": ["Todos"], "total": 30000.0, "premium": "Si", "fecha_servicio": "10/09/2026"})
                    baseDeDatos.append({"telefono": "3333333333", "barrio": "Palermo", "calle": "Santa Fe 200", "piso": "1", "dpto": ["C"], "contrato": "Trimestral", "tratamientos": ["Cucarachas", "Hormigas"], "total": 62100.0, "premium": "Si", "fecha_servicio": "15/07/2026"})
                    baseDeDatos.append({"telefono": "4444444444", "barrio": "San Telmo", "calle": "Defensa 100", "piso": "4", "dpto": ["D"], "contrato": "Puntual", "tratamientos": ["Generales"], "total": 20000.0, "premium": "No", "fecha_servicio": "05/10/2026"})
                    baseDeDatos.append({"telefono": "5555555555", "barrio": "Belgrano", "calle": "Juramento 300", "piso": "5", "dpto": ["E"], "contrato": "Puntual", "tratamientos": ["Cucarachas"], "total": 12000.0, "premium": "No", "fecha_servicio": "20/10/2026"})
                    print("¡5 departamentos de prueba cargados correctamente!")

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