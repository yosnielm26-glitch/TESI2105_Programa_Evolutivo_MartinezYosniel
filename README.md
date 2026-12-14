Planificador de Actividades


Problema que atiende: Ayuda a organizar las tareas diarias del hogar y la rutina personal, calculando el tiempo total requerido al multiplicar la duración de la tarea por las veces que se realiza en el día y sumando un tiempo fijo de preparación. 

Requisito: se requiere Python

Como ejecutarlo: 1 Abre una terminal o consola en la carpeta del repositorio. 2 Ejecuta (bash) python Planificacion_de_Actividades.py

Opciones y funcionamiento: Muestra los tiempos sugeridos, pide el nombre de la actividad, minutos y veces al dia validando los datos, calcula el tiempo total sumando 5 minutos de preparacion, muestra un resumen con analisis de texto y aviso de duracion, permite repetir o salir y al final muestra el historial de la sesion.

Funciones principales en Planificacion_de_Actividades.py: pedir_datos() valida y recibe los datos, calcular_tiempo_total() calcula el total con preparacion, mostrar_resumen() muestra el detalle y analisis de texto, demostrar_arreglo_unidimensional() muestra los tiempos sugeridos, y main() controla el ciclo y el historial.

Ejemplo con datos ficticios: Actividad "Estudio de Python", 30 minutos, 2 veces al dia -> resultado esperado de 65 minutos totales (30 * 2 + 5), categoria academica detectada y aviso de mas de 1 hora.

