# Planificador de actividades - Version 4.0
# TESI 2105 | Laboratorio 5: Arreglos y Cadenas de Caracteres

PREPARACION = 5

TIEMPOS_SUGERIDOS = [15, 30, 45, 60, 90]


# 1. Función con parámetros y valor de retorno
def calcular_tiempo_total(minutos, veces):
    subtotal = minutos * veces
    total = subtotal + PREPARACION
    return total


# 2. Función con parámetros y manipulación de cadenas
def mostrar_resumen(actividad, total):
    print('\n--- Resumen ---')

    # --- OPERACIONES CON CADENAS DE CARACTERES ---
    # a. Longitud de la cadena
    print(f'Tarea: {actividad} (Letras en el nombre: {len(actividad)})')

    # b. Acceso por índice (primer carácter)
    print(f'Inicial de la tarea: {actividad[0]}')

    # c. Recorrido de caracteres
    print('Letras separadas: ', end="")
    for char in actividad:
        print(char, end="-")
    print()

    # d. Búsqueda dentro del texto
    if 'estudio' in actividad.lower() or 'tarea' in actividad.lower():
        print('Categoría detectada: Actividad Académica')

    # e. Transformación de texto
    print(f'Nombre en mayúsculas: {actividad.upper()}')

    print('Total de minutos con preparacion:', total)

    if total > 60:
        print('Aviso: Requiere mas de 1 hora de tu dia.')
    else:
        print('Aviso: Actividad corta, facil de planificar.')

    print('--------------------')


# Función de entrada de datos
def pedir_datos():
    while True:
        actividad = input('Nombre de la actividad: ').strip()
        if actividad:
            break
        print('Error: El nombre de la actividad no puede estar vacío.')

    while True:
        try:
            minutos = int(input('Minutos por actividad: '))
            if minutos <= 0:
                print('Error: Ingresa un número mayor que 0.')
                continue
            break
        except ValueError:
            print('Error: Ingresa un número entero válido.')

    while True:
        try:
            veces = int(input('Veces que la haras al dia: '))
            if veces <= 0:
                print('Error: Ingresa un número mayor que 0.')
                continue
            break
        except ValueError:
            print('Error: Ingresa un número entero válido.')

    return actividad, minutos, veces


# Demo de Arreglo Unidimensional
def demostrar_arreglo_unidimensional():
    print('=== DEMO: ARREGLO UNIDIMENSIONAL ===')
    print('Tiempos sugeridos:', TIEMPOS_SUGERIDOS) # Muestra contenido completo
    print(f'Primer tiempo: {TIEMPOS_SUGERIDOS[0]} min | Tercer tiempo: {TIEMPOS_SUGERIDOS[2]} min') # Acceso por índice

    # Modificación de un elemento (sobre una copia para no alterar el arreglo original)
    tiempos_demo = TIEMPOS_SUGERIDOS.copy()
    tiempos_demo[0] = 20
    print('Arreglo modificado:', tiempos_demo)

    # Recorrido con ciclo
    print('Recorriendo el arreglo:')
    for t in TIEMPOS_SUGERIDOS:
        print(f' - {t} minutos')
    print('--------------------------------------\n')


# Función principal
def main():
    # Demostración requerida del Arreglo Unidimensional
    demostrar_arreglo_unidimensional()

    # Matriz para guardar el historial de la sesión: [actividad, minutos, veces, total]
    historial_actividades = []

    continuar = 'si'

    # Estructura cíclica conservada
    while continuar.lower() == 'si':
        actividad, minutos, veces = pedir_datos()

        # Llamada a la función de cálculo
        total = calcular_tiempo_total(minutos, veces)

        # Llamada a la función de presentación con operaciones de cadenas
        mostrar_resumen(actividad, total)

        # Guardar en el Arreglo Multidimensional (Fila: [actividad, minutos, veces, total])
        historial_actividades.append([actividad, minutos, veces, total])

        continuar = input('Quieres planificar otra actividad? (si/no): ')

    # --- RECORRIDO DEL ARREGLO MULTIDIMENSIONAL ---
    print('\n==========================================')
    print('HISTORIAL DE SESIÓN (Arreglo Multidimensional):')
    for fila in historial_actividades:
        # Acceso por índices [fila][columna]
        print(f'• {fila[0]} -> {fila[1]} min x {fila[2]} vez/veces = {fila[3]} min totales')
    print('==========================================')

    print('Gracias por usar el planificador.')


main()

