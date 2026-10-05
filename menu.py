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
    baseDeDatos = []
    while True:
        menu_art()
        print("----------------------------------")
        print("Bienvenido a BugBuster, seleccione una opcion de las siguientes")
        print("[1] Registrar nuevo servicio")
        print("[2] Ver estadísticas del día")
        print("[3] Reporte de cobros (Máximo y Mínimo)")
        print("[4] Buscar cliente (por barrio, calle o monto)")
        print("[5] Ranking de clientes por facturación ")
        print("[6] Salir del sistema")
        print("[7] [PRUEBA] Cargar 5 departamentos de ejemplo")
        menu_choice = input()
        if menu_choice.isdigit():
            choice = int(menu_choice)
            if validations.menu_range(1,choice,7):

                if choice == 1:
                    f.registrarClientes(baseDeDatos)
                if choice == 2:
                    f.verEstadisticas(baseDeDatos)        
                if choice == 3:
                    f.verExtremos(baseDeDatos)
                if choice == 4:
                    f.buscar_cliente(baseDeDatos)
                if choice == 5: 
                    f.client_ranking(baseDeDatos)     
                if choice == 6:
                    print("Cerrando el sistema. ¡Hasta la próxima!")
                    break
                if choice == 7:
                    baseDeDatos.append(["1111111111", "Palermo", "Thames 1234", "3", "A", "Trimestral", ["Roedores"], 9000.0, False])
                    baseDeDatos.append(["2222222222", "Belgrano", "Cabildo 500", "2", "B", "Puntual", ["Todos"], 30000.0, True])
                    baseDeDatos.append(["3333333333", "Palermo", "Santa Fe 200", "1", "C", "Trimestral", ["Cucarachas", "Hormigas"], 20700.0, False])
                    baseDeDatos.append(["4444444444", "San Telmo", "Defensa 100", "4", "D", "Puntual", ["Generales"], 20000.0, False])
                    baseDeDatos.append(["5555555555", "Belgrano", "Juramento 300", "5", "E", "Puntual", ["Cucarachas"], 12000.0, False])
                    print("¡5 departamentos de prueba cargados correctamente!")
            else:
                print()
                print("Porfavor ingrese una opción válida")
        
        
        else:
            print()
            print("Porfavor Ingrese un numero entero")
