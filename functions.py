import menu as m
import time as t
def client_ranking(baseDeDatos):
    '''Objetivo: Ordenar los registros de mayor a menor por precio acumulado y mostrar el ranking.
    Entrada: baseDeDatos — lista principal donde se almacenan todos los registros.
     '''
    if len(baseDeDatos) == 0:
        print("No hay registros de clientes, volviendo al menu principal....")
        t.sleep(2)
        return  m.menu_art(), m.main_menu(), 
    else:
        ranking = sorted(baseDeDatos, key = lambda cliente: cliente[6], reverse= True)
        print()
        print("\n---CLASIFICACIÓN DE CLIENTES POR FACTURACIÓN---\n")
        print()
        contador = 1
        
        for cliente in (ranking):
            p =  "Si" if cliente[7] == True  else  "No"
            print (f" {contador}  Barrio {cliente[0]}, Calle {cliente[1]}, Piso {cliente[2]}, Dpto {cliente[3]}, Contrato {cliente[4]}, Servicios: {cliente[5]}|  ${cliente[6]}, Premium: {p} ")
            contador += 1
