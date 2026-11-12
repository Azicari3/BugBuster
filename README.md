# BugBuster
Sistema de gestion administrativa para una empresa de servicios de fumigacion.
Permite registrar clientes y servicios, realizar busquedas, consultar
estadisticas, detectar vencimientos, generar presupuestos y mantener
persistencia mediante JSON y archivos de texto.

## Ejecucion

Requisitos:

- Python 3.10 o superior.
- No requiere librerias externas.
- Los archivos del proyecto deben conservarse en la misma carpeta.

Para ejecutar:

```bash
python main.py
```

## a. Descripcion de las mejoras

La segunda parte mantiene la problematica original de administracion de
servicios de fumigacion e incorpora:

1. Persistencia de clientes mediante JSON.
2. Historial de servicios mediante un archivo de texto.
3. Lectura y reutilizacion del historial para generar estadisticas.
4. Busqueda por calle, barrio, importe y telefono.
5. Ranking de clientes por facturacion.
6. Estadisticas de cobros y clientes premium.
7. Facturaciones maximas y minimas.
8. Alertas de renovacion de tratamientos.
9. Presupuestos puntuales y trimestrales.
10. Validacion de nombres, calles, barrios, telefonos y fechas.
11. Manejo de archivos inexistentes o dañados.
12. Prevencion de tratamientos duplicados.
13. Seleccion excluyente del tratamiento Todos.
14. Separacion entre menu, validaciones y funciones.

Tambien se corrigio la registracion de multiples tratamientos: el cliente se
guarda una sola vez despues de terminar la seleccion.

## b. Estructuras de datos

### Diccionarios

Los clientes se representan mediante diccionarios porque cada dato posee una
clave descriptiva: name, number, town, street, dep, contract, service, type,
charge y date.
Tambien se utiliza un diccionario para asociar tratamientos con precios.

### Conjuntos

Los conjuntos se utilizan para impedir tratamientos duplicados, obtener
telefonos unicos y encontrar tratamientos unicos en historial.txt. Se eligio
set porque garantiza que sus valores no se repitan.

### Tuplas

Las tuplas agrupan datos que no necesitan modificarse, como las alertas de
vencimiento y los registros temporales leidos desde historial.txt. Tambien se
usan para retornar alertas y telefonos unicos desde una misma funcion.

## c. Persistencia

client_db.json almacena los datos completos de los clientes. cargar_base()
recupera la informacion con json.load() y guardar_base() la escribe con
json.dump(). Los datos se reutilizan en busquedas, estadisticas, ranking,
extremos y alertas.

historial.txt almacena una linea por tratamiento con fecha, telefono, cliente,
tratamiento y monto. guardar_historial_txt() agrega registros y
leer_historial_txt() los reutiliza para calcular facturacion historica,
tratamientos unicos y cantidades por tratamiento.

## d. Excepciones

Se controlan:

- FileNotFoundError para archivos inexistentes.
- json.JSONDecodeError para JSON dañado.
- OSError para problemas de lectura y escritura.
- ValueError para fechas, montos y contratos invalidos.
- Estructuras JSON que no contienen una lista.

Las fechas invalidas no se sustituyen silenciosamente: se informa el error y
se solicita un nuevo ingreso.

## e. Pruebas unitarias

El archivo `test_functions.py` contiene 10 pruebas unitarias distribuidas de la siguiente manera:

* **Casos válidos (4):** 
  - `prueba_01_precio_trimestral_valido`
  - `prueba_02_presupuesto_valido`
  - `prueba_03_vencimientos_validos`
  - `prueba_04_telefono_valido`
* **Casos inválidos (3):** 
  - `prueba_05_nombre_invalido`
  - `prueba_06_contrato_invalido`
  - `prueba_07_fechas_invalidas`
* **Casos límite (2):** 
  - `prueba_08_precio_cero_limite`
  - `prueba_09_presupuesto_vacio_limite`
* **Caso especial (1):** 
  - `prueba_10_todos_reemplaza_anteriores`
Ejecucion:

```bash
python -m unittest test_functions.py
```

La descripcion de las pruebas no reemplaza el archivo test_functions.py, que
debe formar parte de la entrega.

## f. Cambios respecto de la Parte 1

La Parte 2 conserva el sistema de administracion de servicios de fumigacion y
amplia la primera version mediante:
- persistencia JSON y TXT;
- recuperacion centralizada de archivos;
- validaciones mas estrictas;
- tratamientos sin duplicados;
- tratamiento Todos excluyente;
- fechas validadas;
- estadisticas y ranking;
- alertas de vencimiento;
- presupuestos;
- historial reutilizable;
- manejo explicito de excepciones;
- funciones preparadas para pruebas unitarias.
