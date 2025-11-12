# --------------------------------------------
# PARTE I – BÚSQUEDA SECUENCIAL
# --------------------------------------------

def busqueda_secuencial(lista, elemento):
    """
    Función general para realizar una búsqueda secuencial.
    Recorre cada elemento de la lista hasta encontrar el valor buscado.
    """
    for item in lista:  # Recorremos toda la lista elemento por elemento
        if item.lower() == elemento.lower():  # Comparamos sin distinguir mayúsculas/minúsculas
            return True  # Si lo encontramos, devolvemos True
    return False  # Si termina el ciclo y no lo encontró, devolvemos False


def buscar_producto_agotado(lista_agotados, producto):
    """
    Busca si un producto se encuentra en la lista de productos agotados.
    Retorna la posición o un mensaje informativo.
    """
    for i in range(len(lista_agotados)):  # Recorremos la lista usando índices
        if lista_agotados[i].lower() == producto.lower():  # Comparamos ignorando mayúsculas
            return f"El producto '{producto}' está agotado (posición {i})."
    # Si el bucle termina sin encontrar el producto:
    return f"El producto '{producto}' no está en la lista de agotados."


# --------------------------------------------
# PARTE II – BÚSQUEDA BINARIA
# --------------------------------------------

def busqueda_binaria(lista_ordenada, elemento):
    """
    Implementa una búsqueda binaria clásica.
    Requiere que la lista esté previamente ORDENADA.
    """
    izquierda, derecha = 0, len(lista_ordenada) - 1  # Definimos los límites del arreglo

    # Mientras los límites no se crucen:
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2  # Calculamos el punto medio

        if lista_ordenada[medio] == elemento:
            return True  # Elemento encontrado
        elif lista_ordenada[medio] < elemento:
            izquierda = medio + 1  # Buscamos en la mitad derecha
        else:
            derecha = medio - 1  # Buscamos en la mitad izquierda

    return False  # Si sale del bucle, el elemento no existe


def buscar_calificacion(notas, nota_buscada):
    """
    Aplica la búsqueda binaria para determinar si una calificación existe.
    """
    encontrado = busqueda_binaria(notas, nota_buscada)
    if encontrado:
        return f"La calificación {nota_buscada} se encuentra en el registro."
    else:
        return f"La calificación {nota_buscada} no se encuentra registrada."


def validar_codigo_descuento(codigos, codigo_usuario):
    """
    Verifica si el código de descuento ingresado existe en la lista ordenada.
    """
    encontrado = busqueda_binaria(codigos, codigo_usuario)
    if encontrado:
        return f"El código {codigo_usuario} es válido."
    else:
        return f"El código {codigo_usuario} no existe."


# --------------------------------------------
# PARTE III – BÚSQUEDA EXTERNA (SIMULADA)
# --------------------------------------------

import random  # Se usa para generar datos aleatorios y simular un archivo grande

def generar_cedulas(cantidad=1000):
    """
    Genera una lista simulada de cédulas aleatorias de 8 dígitos.
    """
    return [random.randint(10000000, 99999999) for _ in range(cantidad)]


def busqueda_externa_simulada(cedulas, cedula_buscada):
    """
    Simula una búsqueda externa recorriendo una lista grande.
    En la realidad, este tipo de búsqueda se hace leyendo bloques de un archivo desde disco.
    """
    for i, cedula in enumerate(cedulas):  # enumerate permite tener el índice y el valor
        if cedula == cedula_buscada:  # Si encontramos coincidencia
            return f"Cédula {cedula_buscada} encontrada en la posición {i}."
    # Si el ciclo termina sin encontrar el número
    return f"La cédula {cedula_buscada} no está registrada."


# ============================================
# EJECUCIÓN DE PRUEBAS
# ============================================

# --- Parte I: Secuencial ---
print("=== PARTE I: BÚSQUEDA SECUENCIAL ===")

# Lista de nombres de estudiantes
nombres = ["Ana", "Luis", "Carlos", "María", "Sofía"]
nombre_buscado = "María"
# Verificamos si el nombre está en la lista
print(f"¿Está {nombre_buscado} en la lista? ->", busqueda_secuencial(nombres, nombre_buscado))

# Lista de productos agotados
agotados = ["Leche", "Huevos", "Cereal", "Pan"]
producto = "Cereal"
# Buscamos el producto
print(buscar_producto_agotado(agotados, producto))


# --- Parte II: Binaria ---
print("\n=== PARTE II: BÚSQUEDA BINARIA ===")

# Lista de notas ordenadas
notas = sorted([60, 70, 80, 90, 100])
nota_buscada = 80
# Se aplica búsqueda binaria
print(buscar_calificacion(notas, nota_buscada))

# Lista de códigos ordenados
codigos_descuento = sorted([1023, 2045, 3067, 4089, 5091])
codigo_usuario = 3067
# Verificamos si el código ingresado existe
print(validar_codigo_descuento(codigos_descuento, codigo_usuario))


# --- Parte III: Externa ---
print("\n=== PARTE III: BÚSQUEDA EXTERNA (SIMULADA) ===")

# Se genera una lista grande de cédulas (como si fuera un archivo)
cedulas = generar_cedulas()
# Elegimos una cédula que sí exista para probar la búsqueda
cedula_buscada = random.choice(cedulas)
# Ejecutamos la búsqueda externa simulada
print(busqueda_externa_simulada(cedulas, cedula_buscada))