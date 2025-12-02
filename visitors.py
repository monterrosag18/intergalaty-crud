"""
visitors.py - Visitors Management Module / Módulo de Gestión de Visitantes
Manages all intergalactic visitor operations
Gestiona todas las operaciones de visitantes intergalácticos
"""

from storage import leer_csv, escribir_csv, agregar_a_csv  # Import storage functions / Importar funciones de almacenamiento
from utils import generar_id_unico, pausar, mostrar_mensaje  # Import utility functions / Importar funciones utilitarias


# Define the CSV file name / Definir el nombre del archivo CSV
ARCHIVO_VISITANTES = 'visitantes.csv'

# Define column names for the CSV / Definir nombres de columnas para el CSV
COLUMNAS_VISITANTES = ['id', 'nombre', 'especie', 'estado']


def obtener_ids_existentes():
    """
    Get a set of all existing visitor IDs
    Obtener un set de todos los IDs de visitantes existentes
    
    Uses SET collection to ensure uniqueness
    Usa colección SET para asegurar unicidad
    
    Returns:
        Set of visitor IDs / Set de IDs de visitantes
    """
    # Read all visitors from CSV / Leer todos los visitantes del CSV
    visitantes = leer_csv(ARCHIVO_VISITANTES)
    
    # Create a set (no duplicates allowed) of IDs
    # Crear un set (no se permiten duplicados) de IDs
    # Using set comprehension / Usando comprensión de sets
    ids = {visitante['id'] for visitante in visitantes}
    
    # Return the set / Devolver el set
    return ids


def registrar_visitante():
    """
    Register a new intergalactic visitor
    Registrar un nuevo visitante intergaláctico
    
    Uses DICTIONARY to represent visitor data
    Usa DICCIONARIO para representar datos del visitante
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[VISITORS] REGISTER NEW VISITOR / REGISTRAR NUEVO VISITANTE")
    print("="*60)
    
    # Get existing IDs as a SET / Obtener IDs existentes como un SET
    ids_existentes = obtener_ids_existentes()
    
    # Generate unique ID using recursive function / Generar ID único usando función recursiva
    nuevo_id = generar_id_unico(ids_existentes, prefijo="V")
    
    # Display the generated ID / Mostrar el ID generado
    print(f"[ID] Generated ID / ID Generado: {nuevo_id}")
    
    # Get visitor name / Obtener nombre del visitante
    nombre = input("[INPUT] Visitor Name / Nombre del Visitante: ").strip()
    
    # Validate that name is not empty / Validar que el nombre no esté vacío
    while not nombre:
        print("[ERROR] Name cannot be empty / El nombre no puede estar vacío")
        nombre = input("[INPUT] Visitor Name / Nombre del Visitante: ").strip()
    
    # Get species / Obtener especie
    print("\n[SPECIES] Available species / Especies disponibles:")
    print("  1. Humano")
    print("  2. Androide")
    print("  3. Zylothiano")
    print("  4. Krylliano")
    print("  5. Other / Otro")
    
    # Get species choice / Obtener elección de especie
    opcion_especie = input("\nSelect species / Seleccione especie (1-5): ").strip()
    
    # Dictionary mapping choices to species names / Diccionario mapeando opciones a nombres de especies
    especies_dict = {
        '1': 'Humano',
        '2': 'Androide',
        '3': 'Zylothiano',
        '4': 'Krylliano',
        '5': 'Otro'
    }
    
    # Get species from dictionary or ask for custom / Obtener especie del diccionario o pedir personalizada
    if opcion_especie in especies_dict:
        especie = especies_dict[opcion_especie]
        # If "Other", ask for custom species / Si es "Otro", pedir especie personalizada
        if especie == 'Otro':
            especie = input("[INPUT] Enter species name / Ingrese nombre de especie: ").strip()
    else:
        # Default to "Unknown" / Por defecto "Desconocido"
        especie = "Desconocido"
    
    # New visitors are always Active / Nuevos visitantes siempre están Activos
    estado = "Activo"
    
    # Create visitor DICTIONARY / Crear DICCIONARIO de visitante
    # This is the key data structure for representing a visitor
    # Esta es la estructura de datos clave para representar un visitante
    nuevo_visitante = {
        'id': nuevo_id,
        'nombre': nombre,
        'especie': especie,
        'estado': estado
    }
    
    # Add to CSV file / Agregar al archivo CSV
    agregar_a_csv(ARCHIVO_VISITANTES, nuevo_visitante, COLUMNAS_VISITANTES)
    
    # Success message / Mensaje de éxito
    print("\n[OK] Visitor registered successfully!")
    print("[OK] ¡Visitante registrado exitosamente!")
    print(f"[USER] {nombre} ({especie}) - ID: {nuevo_id}")
    
    # Pause before returning / Pausar antes de regresar
    pausar()


def listar_visitantes():
    """
    List all visitors using TUPLES for immutable display
    Listar todos los visitantes usando TUPLAS para visualización inmutable
    
    Uses LIST to load data and TUPLES to display it
    Usa LISTA para cargar datos y TUPLAS para mostrarlos
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[LIST] VISITOR LIST / LISTA DE VISITANTES")
    print("="*60)
    
    # Read all visitors into a LIST / Leer todos los visitantes en una LISTA
    visitantes = leer_csv(ARCHIVO_VISITANTES)
    
    # Check if there are any visitors / Verificar si hay visitantes
    if not visitantes:
        print("\n[WARNING] No visitors registered / No hay visitantes registrados")
        pausar()
        return
    
    # Display header / Mostrar encabezado
    print(f"\n{'ID':<8} {'Name/Nombre':<25} {'Species/Especie':<20} {'Status/Estado':<15}")
    print("-" * 70)
    
    # Loop through each visitor / Recorrer cada visitante
    for visitante in visitantes:
        # Convert dictionary to TUPLE for immutable display
        # Convertir diccionario a TUPLA para visualización inmutable
        # Tuples cannot be modified, perfect for display-only data
        # Las tuplas no pueden modificarse, perfectas para datos de solo visualización
        datos_tupla = (
            visitante['id'],
            visitante['nombre'],
            visitante['especie'],
            visitante['estado']
        )
        
        # Unpack tuple and display / Desempaquetar tupla y mostrar
        print(f"{datos_tupla[0]:<8} {datos_tupla[1]:<25} {datos_tupla[2]:<20} {datos_tupla[3]:<15}")
    
    # Show total count / Mostrar total
    print(f"\n[STATS] Total visitors / Total de visitantes: {len(visitantes)}")
    
    # Pause before returning / Pausar antes de regresar
    pausar()


def buscar_visitante():
    """
    Search for a visitor by ID
    Buscar un visitante por ID
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[SEARCH] SEARCH VISITOR / BUSCAR VISITANTE")
    print("="*60)
    
    # Get ID to search / Obtener ID a buscar
    id_buscar = input("\n[ID] Enter Visitor ID / Ingrese ID del Visitante: ").strip().upper()
    
    # Read all visitors / Leer todos los visitantes
    visitantes = leer_csv(ARCHIVO_VISITANTES)
    
    # Search for the visitor / Buscar el visitante
    visitante_encontrado = None
    
    # Loop through visitors LIST / Recorrer LISTA de visitantes
    for visitante in visitantes:
        # Check if ID matches / Verificar si el ID coincide
        if visitante['id'] == id_buscar:
            visitante_encontrado = visitante
            break  # Exit loop when found / Salir del bucle al encontrar
    
    # Display results / Mostrar resultados
    if visitante_encontrado:
        # Found! Show details / ¡Encontrado! Mostrar detalles
        print("\n[OK] Visitor found / Visitante encontrado:")
        print(f"  [ID] ID: {visitante_encontrado['id']}")
        print(f"  [USER] Name / Nombre: {visitante_encontrado['nombre']}")
        print(f"  [SPECIES] Species / Especie: {visitante_encontrado['especie']}")
        print(f"  [STATS] Status / Estado: {visitante_encontrado['estado']}")
    else:
        # Not found / No encontrado
        print(f"\n[ERROR] Visitor with ID '{id_buscar}' not found")
        print(f"[ERROR] Visitante con ID '{id_buscar}' no encontrado")
    
    # Pause before returning / Pausar antes de regresar
    pausar()


def actualizar_estado_visitante():
    """
    Update a visitor's status (Active/Retired)
    Actualizar el estado de un visitante (Activo/Retirado)
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[UPDATE] UPDATE VISITOR STATUS / ACTUALIZAR ESTADO DE VISITANTE")
    print("="*60)
    
    # Get ID to update / Obtener ID a actualizar
    id_buscar = input("\n[ID] Enter Visitor ID / Ingrese ID del Visitante: ").strip().upper()
    
    # Read all visitors into a LIST / Leer todos los visitantes en una LISTA
    visitantes = leer_csv(ARCHIVO_VISITANTES)
    
    # Flag to track if we found the visitor / Bandera para rastrear si encontramos el visitante
    encontrado = False
    
    # Loop through the list / Recorrer la lista
    for visitante in visitantes:
        # Check if this is the visitor we want / Verificar si este es el visitante que queremos
        if visitante['id'] == id_buscar:
            encontrado = True
            
            # Show current status / Mostrar estado actual
            print(f"\n[USER] Visitor / Visitante: {visitante['nombre']}")
            print(f"[STATS] Current status / Estado actual: {visitante['estado']}")
            
            # Ask for new status / Pedir nuevo estado
            print("\nNew status options / Opciones de nuevo estado:")
            print("  1. Activo")
            print("  2. Retirado")
            
            opcion = input("\nSelect option / Seleccione opción (1-2): ").strip()
            
            # Update based on choice / Actualizar según elección
            if opcion == '1':
                visitante['estado'] = 'Activo'
            elif opcion == '2':
                visitante['estado'] = 'Retirado'
            else:
                print("[ERROR] Invalid option / Opción inválida")
                pausar()
                return
            
            # Show confirmation / Mostrar confirmación
            print(f"\n[OK] Status updated to: {visitante['estado']}")
            print(f"[OK] Estado actualizado a: {visitante['estado']}")
            
            break  # Exit loop / Salir del bucle
    
    # Check if visitor was found / Verificar si se encontró el visitante
    if not encontrado:
        print(f"\n[ERROR] Visitor with ID '{id_buscar}' not found")
        print(f"[ERROR] Visitante con ID '{id_buscar}' no encontrado")
        pausar()
        return
    
    # Save updated data back to CSV / Guardar datos actualizados de vuelta al CSV
    escribir_csv(ARCHIVO_VISITANTES, visitantes, COLUMNAS_VISITANTES)
    
    # Pause before returning / Pausar antes de regresar
    pausar()


def eliminar_visitante():
    """
    Delete a visitor (mark as deleted, keeping data integrity)
    Eliminar un visitante (marcar como eliminado, manteniendo integridad de datos)
    
    Decision: We change status to "Eliminado" instead of deleting the row
    Decisión: Cambiamos el estado a "Eliminado" en lugar de borrar la fila
    This preserves historical data / Esto preserva datos históricos
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[DELETE] DELETE VISITOR / ELIMINAR VISITANTE")
    print("="*60)
    
    # Get ID to delete / Obtener ID a eliminar
    id_buscar = input("\n[ID] Enter Visitor ID to delete / Ingrese ID del Visitante a eliminar: ").strip().upper()
    
    # Read all visitors / Leer todos los visitantes
    visitantes = leer_csv(ARCHIVO_VISITANTES)
    
    # Flag to track if found / Bandera para rastrear si se encontró
    encontrado = False
    
    # Loop through visitors / Recorrer visitantes
    for visitante in visitantes:
        if visitante['id'] == id_buscar:
            encontrado = True
            
            # Show visitor info / Mostrar info del visitante
            print(f"\n[USER] Visitor / Visitante: {visitante['nombre']}")
            print(f"[SPECIES] Species / Especie: {visitante['especie']}")
            
            # Confirm deletion / Confirmar eliminación
            confirmacion = input("\n[WARNING] Are you sure? (yes/no) / ¿Está seguro? (si/no): ").strip().lower()
            
            if confirmacion in ['yes', 'si', 's', 'y']:
                # Mark as deleted instead of removing from list
                # Marcar como eliminado en lugar de remover de la lista
                # This approach maintains data integrity and allows for auditing
                # Este enfoque mantiene integridad de datos y permite auditoría
                visitante['estado'] = 'Eliminado'
                
                print("\n[OK] Visitor marked as deleted / Visitante marcado como eliminado")
            else:
                print("\n[X] Deletion cancelled / Eliminación cancelada")
                pausar()
                return
            
            break
    
    # Check if found / Verificar si se encontró
    if not encontrado:
        print(f"\n[ERROR] Visitor with ID '{id_buscar}' not found")
        print(f"[ERROR] Visitante con ID '{id_buscar}' no encontrado")
        pausar()
        return
    
    # Save changes / Guardar cambios
    escribir_csv(ARCHIVO_VISITANTES, visitantes, COLUMNAS_VISITANTES)
    
    # Pause / Pausar
    pausar()


def mostrar_estadisticas_visitantes():
    """
    Show visitor statistics
    Mostrar estadísticas de visitantes
    
    Uses DICTIONARY for counting and SET for unique values
    Usa DICCIONARIO para conteo y SET para valores únicos
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[STATS] VISITOR STATISTICS / ESTADÍSTICAS DE VISITANTES")
    print("="*60)
    
    # Read all visitors into a LIST / Leer todos los visitantes en una LISTA
    visitantes = leer_csv(ARCHIVO_VISITANTES)
    
    # Check if there are visitors / Verificar si hay visitantes
    if not visitantes:
        print("\n[WARNING] No data available / No hay datos disponibles")
        pausar()
        return
    
    # STATISTICS 1: Total count / ESTADÍSTICA 1: Conteo total
    total = len(visitantes)
    print(f"\n[USERS] Total visitors / Total de visitantes: {total}")
    
    # STATISTICS 2: Count by species using DICTIONARY
    # ESTADÍSTICA 2: Conteo por especie usando DICCIONARIO
    especies_dict = {}  # Initialize empty dictionary / Inicializar diccionario vacío
    
    # Loop through all visitors / Recorrer todos los visitantes
    for visitante in visitantes:
        especie = visitante['especie']
        
        # If species already in dictionary, increment count
        # Si la especie ya está en el diccionario, incrementar conteo
        if especie in especies_dict:
            especies_dict[especie] += 1
        else:
            # First occurrence, initialize to 1 / Primera ocurrencia, inicializar a 1
            especies_dict[especie] = 1
    
    # Display species statistics / Mostrar estadísticas de especies
    print("\n[SPECIES] Visitors by species / Visitantes por especie:")
    for especie, cantidad in especies_dict.items():
        print(f"  {especie}: {cantidad}")
    
    # STATISTICS 3: Count by status using DICTIONARY
    # ESTADÍSTICA 3: Conteo por estado usando DICCIONARIO
    estados_dict = {}
    
    for visitante in visitantes:
        estado = visitante['estado']
        estados_dict[estado] = estados_dict.get(estado, 0) + 1
    
    # Display status statistics / Mostrar estadísticas de estado
    print("\n[STATS] Visitors by status / Visitantes por estado:")
    for estado, cantidad in estados_dict.items():
        print(f"  {estado}: {cantidad}")
    
    # STATISTICS 4: Unique species count using SET
    # ESTADÍSTICA 4: Conteo de especies únicas usando SET
    # A set automatically removes duplicates / Un set automáticamente remueve duplicados
    especies_unicas = {visitante['especie'] for visitante in visitantes}
    
    print(f"\n[UNIQUE] Unique species registered / Especies únicas registradas: {len(especies_unicas)}")
    print(f"   Species / Especies: {', '.join(especies_unicas)}")
    
    # Pause / Pausar
    pausar()


def menu_visitantes():
    """
    Display the visitors management menu
    Mostrar el menú de gestión de visitantes
    
    Returns:
        User's menu choice / Elección de menú del usuario
    """
    # Show menu header / Mostrar encabezado de menú
    print("\n" + "="*60)
    print("[VISITORS] VISITOR MANAGEMENT / GESTIÓN DE VISITANTES")
    print("="*60)
    
    # Show menu options / Mostrar opciones de menú
    print("\n1. Register new visitor / Registrar nuevo visitante")
    print("2. List all visitors / Listar todos los visitantes")
    print("3. Search visitor / Buscar visitante")
    print("4. Update visitor status / Actualizar estado de visitante")
    print("5. Delete visitor / Eliminar visitante")
    print("6. Show statistics / Mostrar estadísticas")
    print("0. Return to main menu / Regresar al menú principal")
    
    # Get user choice / Obtener elección del usuario
    opcion = input("\n[>] Select option / Seleccione opción: ").strip()
    
    # Return the choice / Devolver la elección
    return opcion
