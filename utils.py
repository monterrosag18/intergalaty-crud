"""
utils.py - Utility Functions Module / Módulo de Funciones Utilitarias
Contains helper functions using *args, **kwargs, and recursion
Contiene funciones auxiliares usando *args, **kwargs, y recursión
"""


def mostrar_mensaje(*args, separador=" | "):
    """
    Display multiple message parts with a custom separator (*args example)
    Mostrar múltiples partes de mensaje con un separador personalizado (ejemplo *args)
    
    *args allows us to pass any number of arguments
    *args nos permite pasar cualquier número de argumentos
    
    Args:
        *args: Variable number of message parts / Número variable de partes de mensaje
        separador: String to separate the parts / Cadena para separar las partes
    """
    # Join all arguments with the separator / Unir todos los argumentos con el separador
    mensaje_completo = separador.join(str(arg) for arg in args)
    
    # Print the complete message / Imprimir el mensaje completo
    print(mensaje_completo)


def sumar_valores(*numeros):
    """
    Sum any number of numeric values (*args example)
    Sumar cualquier número de valores numéricos (ejemplo *args)
    
    This demonstrates how *args can accept multiple arguments
    Esto demuestra cómo *args puede aceptar múltiples argumentos
    
    Args:
        *numeros: Variable number of numbers to sum / Número variable de números a sumar
    
    Returns:
        Sum of all numbers / Suma de todos los números
    """
    # Start with zero / Comenzar con cero
    total = 0
    
    # Add each number to the total / Agregar cada número al total
    for numero in numeros:
        total += numero
    
    # Return the final sum / Devolver la suma final
    return total


def crear_registro(**kwargs):
    """
    Create a record from keyword arguments (**kwargs example)
    Crear un registro desde argumentos con nombre (**kwargs ejemplo)
    
    **kwargs allows us to pass any number of named arguments
    **kwargs nos permite pasar cualquier número de argumentos con nombre
    
    Args:
        **kwargs: Variable number of key-value pairs / Número variable de pares clave-valor
    
    Returns:
        Dictionary with all provided data / Diccionario con todos los datos proporcionados
    """
    # Create an empty dictionary / Crear un diccionario vacío
    registro = {}
    
    # Add all keyword arguments to the dictionary / Agregar todos los argumentos con nombre al diccionario
    for clave, valor in kwargs.items():
        registro[clave] = valor
    
    # Return the complete record / Devolver el registro completo
    return registro


def filtrar_por_criterios(lista_datos, **criterios):
    """
    Filter a list of dictionaries by multiple criteria (**kwargs example)
    Filtrar una lista de diccionarios por múltiples criterios (ejemplo **kwargs)
    
    This is useful for searching with flexible parameters
    Esto es útil para buscar con parámetros flexibles
    
    Args:
        lista_datos: List of dictionaries to filter / Lista de diccionarios a filtrar
        **criterios: Key-value pairs for filtering / Pares clave-valor para filtrado
    
    Returns:
        Filtered list / Lista filtrada
    """
    # Start with the full list / Comenzar con la lista completa
    resultados = lista_datos
    
    # Apply each filter criterion / Aplicar cada criterio de filtro
    for clave, valor in criterios.items():
        # Filter the list to only include items matching this criterion
        # Filtrar la lista para incluir solo elementos que coincidan con este criterio
        resultados = [item for item in resultados if item.get(clave) == valor]
    
    # Return filtered results / Devolver resultados filtrados
    return resultados


def contar_recursivo(lista, indice=0):
    """
    Count items in a list using recursion (recursive function example)
    Contar elementos en una lista usando recursión (ejemplo de función recursiva)
    
    This is a simple example of recursion for educational purposes
    Este es un ejemplo simple de recursión con propósitos educativos
    
    Args:
        lista: List to count / Lista a contar
        indice: Current index (used in recursion) / Índice actual (usado en recursión)
    
    Returns:
        Number of items in list / Número de elementos en la lista
    """
    # Base case: if index reaches the end of list / Caso base: si el índice llega al final de la lista
    if indice >= len(lista):
        # Return 0 (no more items to count) / Devolver 0 (no hay más elementos que contar)
        return 0
    
    # Recursive case: count this item + count the rest
    # Caso recursivo: contar este elemento + contar el resto
    # 1 (current item) + recursive call for the next items
    # 1 (elemento actual) + llamada recursiva para los siguientes elementos
    return 1 + contar_recursivo(lista, indice + 1)


def buscar_recursivo(lista, objetivo, indice=0):
    """
    Search for an item in a list using recursion
    Buscar un elemento en una lista usando recursión
    
    Args:
        lista: List to search in / Lista donde buscar
        objetivo: Item to find / Elemento a encontrar
        indice: Current index / Índice actual
    
    Returns:
        Index of item if found, -1 if not found / Índice del elemento si se encuentra, -1 si no
    """
    # Base case 1: reached end of list without finding / Caso base 1: llegamos al final sin encontrar
    if indice >= len(lista):
        # Item not found / Elemento no encontrado
        return -1
    
    # Base case 2: found the item / Caso base 2: encontramos el elemento
    if lista[indice] == objetivo:
        # Return the current index / Devolver el índice actual
        return indice
    
    # Recursive case: search in the rest of the list
    # Caso recursivo: buscar en el resto de la lista
    return buscar_recursivo(lista, objetivo, indice + 1)


def generar_id_unico(ids_existentes, prefijo="ID", inicio=1):
    """
    Generate a unique ID using recursion
    Generar un ID único usando recursión
    
    Args:
        ids_existentes: Set of existing IDs / Set de IDs existentes
        prefijo: Prefix for the ID / Prefijo para el ID
        inicio: Starting number / Número inicial
    
    Returns:
        Unique ID string / Cadena de ID única
    """
    # Generate the ID with zero-padding / Generar el ID con ceros a la izquierda
    nuevo_id = f"{prefijo}{inicio:03d}"
    
    # Base case: if ID doesn't exist, return it / Caso base: si el ID no existe, devolverlo
    if nuevo_id not in ids_existentes:
        return nuevo_id
    
    # Recursive case: try the next number / Caso recursivo: probar el siguiente número
    return generar_id_unico(ids_existentes, prefijo, inicio + 1)


def validar_entrada(mensaje, opciones_validas):
    """
    Validate user input recursively until a valid option is provided
    Validar entrada del usuario recursivamente hasta que se proporcione una opción válida
    
    Args:
        mensaje: Prompt message / Mensaje de solicitud
        opciones_validas: List/set of valid options / Lista/set de opciones válidas
    
    Returns:
        Valid user input / Entrada válida del usuario
    """
    # Get user input / Obtener entrada del usuario
    entrada = input(mensaje).strip()
    
    # Check if input is valid / Verificar si la entrada es válida
    if entrada in opciones_validas:
        # Valid input, return it / Entrada válida, devolverla
        return entrada
    
    # Invalid input, show error and try again (recursion)
    # Entrada inválida, mostrar error e intentar de nuevo (recursión)
    print(f"[ERROR] Invalid option. Please choose from: {', '.join(opciones_validas)}")
    print(f"[ERROR] Opción inválida. Por favor elija de: {', '.join(opciones_validas)}")
    
    # Recursive call / Llamada recursiva
    return validar_entrada(mensaje, opciones_validas)


def pausar():
    """
    Simple function to pause and wait for user
    Función simple para pausar y esperar al usuario
    """
    # Wait for user to press Enter / Esperar a que el usuario presione Enter
    input("\n[PAUSE] Press Enter to continue / Presiona Enter para continuar...")


def limpiar_pantalla():
    """
    Clear the screen (works on most systems)
    Limpiar la pantalla (funciona en la mayoría de sistemas)
    """
    # Import os module / Importar módulo os
    import os
    
    # Clear command varies by operating system / El comando clear varía según el sistema operativo
    # 'cls' for Windows, 'clear' for Unix/Linux/Mac
    # 'cls' para Windows, 'clear' para Unix/Linux/Mac
    os.system('clear' if os.name != 'nt' else 'cls')
