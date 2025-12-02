"""
artifacts.py - Artifacts Management Module / Módulo de Gestión de Artefactos
Manages recovered intergalactic artifacts
Gestiona artefactos intergalácticos recuperados
"""

from storage import leer_csv, escribir_csv, agregar_a_csv  # Import storage functions / Importar funciones de almacenamiento
from utils import generar_id_unico, pausar, filtrar_por_criterios  # Import utility functions / Importar funciones utilitarias


# Define file and columns / Definir archivo y columnas
ARCHIVO_ARTEFACTOS = 'artefactos.csv'
COLUMNAS_ARTEFACTOS = ['codigo', 'descripcion', 'rareza', 'estatus']


def obtener_codigos_existentes():
    """
    Get a SET of all existing artifact codes
    Obtener un SET de todos los códigos de artefactos existentes
    
    Uses SET to ensure uniqueness / Usa SET para asegurar unicidad
    """
    # Read all artifacts / Leer todos los artefactos
    artefactos = leer_csv(ARCHIVO_ARTEFACTOS)
    
    # Create a set of codes / Crear un set de códigos
    codigos = {artefacto['codigo'] for artefacto in artefactos}
    
    # Return the set / Devolver el set
    return codigos


def registrar_artefacto():
    """
    Register a new artifact
    Registrar un nuevo artefacto
    
    Uses DICTIONARY to represent artifact data
    Usa DICCIONARIO para representar datos del artefacto
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[ARTIFACTS] REGISTER NEW ARTIFACT / REGISTRAR NUEVO ARTEFACTO")
    print("="*60)
    
    # Get existing codes as SET / Obtener códigos existentes como SET
    codigos_existentes = obtener_codigos_existentes()
    
    # Generate unique code / Generar código único
    nuevo_codigo = generar_id_unico(codigos_existentes, prefijo="ART")
    
    # Display generated code / Mostrar código generado
    print(f"[ID] Generated code / Código generado: {nuevo_codigo}")
    
    # Get description / Obtener descripción
    descripcion = input("[INPUT] Artifact description / Descripción del artefacto: ").strip()
    
    # Validate description / Validar descripción
    while not descripcion:
        print("[ERROR] Description cannot be empty / La descripción no puede estar vacía")
        descripcion = input("[INPUT] Artifact description / Descripción del artefacto: ").strip()
    
    # Get rarity level / Obtener nivel de rareza
    print("\n[RARITY] Rarity levels / Niveles de rareza:")
    print("  1. Bajo (Common / Común)")
    print("  2. Medio (Uncommon / Poco común)")
    print("  3. Alto (Rare / Raro)")
    print("  4. Prohibido (Forbidden / Prohibido)")
    
    opcion_rareza = input("\nSelect rarity / Seleccione rareza (1-4): ").strip()
    
    # Dictionary for rarity mapping / Diccionario para mapeo de rareza
    rareza_dict = {
        '1': 'Bajo',
        '2': 'Medio',
        '3': 'Alto',
        '4': 'Prohibido'
    }
    
    # Get rarity from dictionary or default / Obtener rareza del diccionario o por defecto
    rareza = rareza_dict.get(opcion_rareza, 'Bajo')
    
    # Default status for new artifacts / Estado por defecto para nuevos artefactos
    estatus = 'Almacenado'
    
    # Create artifact DICTIONARY / Crear DICCIONARIO de artefacto
    nuevo_artefacto = {
        'codigo': nuevo_codigo,
        'descripcion': descripcion,
        'rareza': rareza,
        'estatus': estatus
    }
    
    # Add to CSV / Agregar al CSV
    agregar_a_csv(ARCHIVO_ARTEFACTOS, nuevo_artefacto, COLUMNAS_ARTEFACTOS)
    
    # Success message / Mensaje de éxito
    print("\n[OK] Artifact registered successfully!")
    print("[OK] ¡Artefacto registrado exitosamente!")
    print(f"[ARTIFACTS] {descripcion} - {rareza} - {nuevo_codigo}")
    
    # Pause / Pausar
    pausar()


def listar_artefactos():
    """
    List all artifacts using TUPLES for display
    Listar todos los artefactos usando TUPLAS para visualización
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[LIST] ARTIFACT LIST / LISTA DE ARTEFACTOS")
    print("="*60)
    
    # Read all artifacts into a LIST / Leer todos los artefactos en una LISTA
    artefactos = leer_csv(ARCHIVO_ARTEFACTOS)
    
    # Check if there are artifacts / Verificar si hay artefactos
    if not artefactos:
        print("\n[WARNING] No artifacts registered / No hay artefactos registrados")
        pausar()
        return
    
    # Display header / Mostrar encabezado
    print(f"\n{'Code/Código':<10} {'Description/Descripción':<30} {'Rarity/Rareza':<15} {'Status/Estatus':<15}")
    print("-" * 72)
    
    # Loop through each artifact / Recorrer cada artefacto
    for artefacto in artefactos:
        # Convert to TUPLE for immutable display
        # Convertir a TUPLA para visualización inmutable
        datos_tupla = (
            artefacto['codigo'],
            artefacto['descripcion'][:28],  # Truncate long descriptions / Truncar descripciones largas
            artefacto['rareza'],
            artefacto['estatus']
        )
        
        # Display tuple data / Mostrar datos de tupla
        print(f"{datos_tupla[0]:<10} {datos_tupla[1]:<30} {datos_tupla[2]:<15} {datos_tupla[3]:<15}")
    
    # Show total / Mostrar total
    print(f"\n[STATS] Total artifacts / Total de artefactos: {len(artefactos)}")
    
    # Pause / Pausar
    pausar()


def buscar_artefacto():
    """
    Search for an artifact by code
    Buscar un artefacto por código
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[SEARCH] SEARCH ARTIFACT / BUSCAR ARTEFACTO")
    print("="*60)
    
    # Get code to search / Obtener código a buscar
    codigo_buscar = input("\n[ID] Enter artifact code / Ingrese código del artefacto: ").strip().upper()
    
    # Read all artifacts / Leer todos los artefactos
    artefactos = leer_csv(ARCHIVO_ARTEFACTOS)
    
    # Search for artifact / Buscar artefacto
    artefacto_encontrado = None
    
    for artefacto in artefactos:
        if artefacto['codigo'] == codigo_buscar:
            artefacto_encontrado = artefacto
            break
    
    # Display results / Mostrar resultados
    if artefacto_encontrado:
        print("\n[OK] Artifact found / Artefacto encontrado:")
        print(f"  [ID] Code / Código: {artefacto_encontrado['codigo']}")
        print(f"  [INPUT] Description / Descripción: {artefacto_encontrado['descripcion']}")
        print(f"  [RARITY] Rarity / Rareza: {artefacto_encontrado['rareza']}")
        print(f"  [STATS] Status / Estatus: {artefacto_encontrado['estatus']}")
    else:
        print(f"\n[ERROR] Artifact with code '{codigo_buscar}' not found")
        print(f"[ERROR] Artefacto con código '{codigo_buscar}' no encontrado")
    
    # Pause / Pausar
    pausar()


def clasificar_artefactos_por_rareza(**kwargs):
    """
    Classify artifacts by rarity and other criteria using **kwargs
    Clasificar artefactos por rareza y otros criterios usando **kwargs
    
    This function demonstrates the use of **kwargs for flexible filtering
    Esta función demuestra el uso de **kwargs para filtrado flexible
    
    Args:
        **kwargs: Variable keyword arguments for filtering (rareza, estatus, etc.)
                  Argumentos variables con nombre para filtrado (rareza, estatus, etc.)
    
    Returns:
        Filtered list of artifacts / Lista filtrada de artefactos
    """
    # Read all artifacts / Leer todos los artefactos
    artefactos = leer_csv(ARCHIVO_ARTEFACTOS)
    
    # Start with all artifacts / Comenzar con todos los artefactos
    resultados = artefactos
    
    # Apply each filter from kwargs / Aplicar cada filtro de kwargs
    # The ** operator unpacks keyword arguments / El operador ** desempaqueta argumentos con nombre
    for clave, valor in kwargs.items():
        # Filter the list based on this criterion
        # Filtrar la lista basándose en este criterio
        resultados = [art for art in resultados if art.get(clave) == valor]
    
    # Return filtered results / Devolver resultados filtrados
    return resultados


def mostrar_clasificacion_artefactos():
    """
    Show artifact classification menu and results
    Mostrar menú de clasificación de artefactos y resultados
    
    This function uses clasificar_artefactos_por_rareza() with **kwargs
    Esta función usa clasificar_artefactos_por_rareza() con **kwargs
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[CLASSIFY] CLASSIFY ARTIFACTS / CLASIFICAR ARTEFACTOS")
    print("="*60)
    
    # Show options / Mostrar opciones
    print("\nFilter by / Filtrar por:")
    print("1. Rarity only / Solo rareza")
    print("2. Status only / Solo estatus")
    print("3. Rarity and Status / Rareza y Estatus")
    
    opcion = input("\nSelect option / Seleccione opción: ").strip()
    
    # Initialize filter dictionary / Inicializar diccionario de filtros
    filtros = {}
    
    if opcion in ['1', '3']:
        # Get rarity filter / Obtener filtro de rareza
        print("\nRarity / Rareza:")
        print("1. Bajo")
        print("2. Medio")
        print("3. Alto")
        print("4. Prohibido")
        
        rareza_opcion = input("Select / Seleccione: ").strip()
        rareza_map = {'1': 'Bajo', '2': 'Medio', '3': 'Alto', '4': 'Prohibido'}
        
        if rareza_opcion in rareza_map:
            # Add to filters dictionary / Agregar al diccionario de filtros
            filtros['rareza'] = rareza_map[rareza_opcion]
    
    if opcion in ['2', '3']:
        # Get status filter / Obtener filtro de estatus
        print("\nStatus / Estatus:")
        print("1. Almacenado")
        print("2. En Estudio")
        print("3. Destruido")
        
        estatus_opcion = input("Select / Seleccione: ").strip()
        estatus_map = {'1': 'Almacenado', '2': 'En Estudio', '3': 'Destruido'}
        
        if estatus_opcion in estatus_map:
            # Add to filters dictionary / Agregar al diccionario de filtros
            filtros['estatus'] = estatus_map[estatus_opcion]
    
    # Call the function with **kwargs (unpacking the filters dictionary)
    # Llamar la función con **kwargs (desempaquetando el diccionario de filtros)
    # This is the KEY demonstration of **kwargs usage!
    # ¡Esta es la demostración CLAVE del uso de **kwargs!
    resultados = clasificar_artefactos_por_rareza(**filtros)
    
    # Display results / Mostrar resultados
    print(f"\n[STATS] Artifacts found / Artefactos encontrados: {len(resultados)}")
    
    if resultados:
        print(f"\n{'Code/Código':<10} {'Description/Descripción':<30} {'Rarity/Rareza':<15} {'Status/Estatus':<15}")
        print("-" * 72)
        
        for art in resultados:
            print(f"{art['codigo']:<10} {art['descripcion'][:28]:<30} {art['rareza']:<15} {art['estatus']:<15}")
    else:
        print("[WARNING] No artifacts match the criteria / No hay artefactos que coincidan con los criterios")
    
    # Pause / Pausar
    pausar()


def mostrar_estadisticas_artefactos():
    """
    Show artifact statistics
    Mostrar estadísticas de artefactos
    
    Uses DICTIONARY for counting
    Usa DICCIONARIO para conteo
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[STATS] ARTIFACT STATISTICS / ESTADÍSTICAS DE ARTEFACTOS")
    print("="*60)
    
    # Read all artifacts / Leer todos los artefactos
    artefactos = leer_csv(ARCHIVO_ARTEFACTOS)
    
    if not artefactos:
        print("\n[WARNING] No data available / No hay datos disponibles")
        pausar()
        return
    
    # Total count / Conteo total
    total = len(artefactos)
    print(f"\n[ARTIFACTS] Total artifacts / Total de artefactos: {total}")
    
    # Count by rarity using DICTIONARY / Conteo por rareza usando DICCIONARIO
    rareza_dict = {}
    
    for artefacto in artefactos:
        rareza = artefacto['rareza']
        rareza_dict[rareza] = rareza_dict.get(rareza, 0) + 1
    
    # Display rarity statistics / Mostrar estadísticas de rareza
    print("\n[RARITY] Artifacts by rarity / Artefactos por rareza:")
    for rareza, cantidad in rareza_dict.items():
        print(f"  {rareza}: {cantidad}")
    
    # Count by status using DICTIONARY / Conteo por estatus usando DICCIONARIO
    estatus_dict = {}
    
    for artefacto in artefactos:
        estatus = artefacto['estatus']
        estatus_dict[estatus] = estatus_dict.get(estatus, 0) + 1
    
    # Display status statistics / Mostrar estadísticas de estatus
    print("\n[STATS] Artifacts by status / Artefactos por estatus:")
    for estatus, cantidad in estatus_dict.items():
        print(f"  {estatus}: {cantidad}")
    
    # Count forbidden artifacts (high security concern)
    # Contar artefactos prohibidos (alta preocupación de seguridad)
    prohibidos = sum(1 for art in artefactos if art['rareza'] == 'Prohibido')
    print(f"\n[WARNING] Forbidden artifacts / Artefactos prohibidos: {prohibidos}")
    
    # Pause / Pausar
    pausar()


def eliminar_artefacto():
    """
    Delete an artifact (mark as destroyed)
    Eliminar un artefacto (marcar como destruido)
    """
    # Show header / Mostrar encabezado
    print("\n" + "="*60)
    print("[DELETE] DELETE ARTIFACT / ELIMINAR ARTEFACTO")
    print("="*60)
    
    # Get code to delete / Obtener código a eliminar
    codigo_buscar = input("\n[ID] Enter artifact code to delete / Ingrese código del artefacto a eliminar: ").strip().upper()
    
    # Read all artifacts / Leer todos los artefactos
    artefactos = leer_csv(ARCHIVO_ARTEFACTOS)
    
    # Find artifact / Buscar artefacto
    encontrado = False
    
    for artefacto in artefactos:
        if artefacto['codigo'] == codigo_buscar:
            encontrado = True
            
            # Show info / Mostrar información
            print(f"\n[ARTIFACTS] Artifact / Artefacto: {artefacto['descripcion']}")
            print(f"[RARITY] Rarity / Rareza: {artefacto['rareza']}")
            
            # Confirm deletion / Confirmar eliminación
            confirmacion = input("\n[WARNING] Mark as destroyed? (yes/no) / ¿Marcar como destruido? (si/no): ").strip().lower()
            
            if confirmacion in ['yes', 'si', 's', 'y']:
                # Mark as destroyed / Marcar como destruido
                artefacto['estatus'] = 'Destruido'
                print("\n[OK] Artifact marked as destroyed / Artefacto marcado como destruido")
            else:
                print("\n[X] Operation cancelled / Operación cancelada")
                pausar()
                return
            
            break
    
    if not encontrado:
        print(f"\n[ERROR] Artifact with code '{codigo_buscar}' not found")
        print(f"[ERROR] Artefacto con código '{codigo_buscar}' no encontrado")
        pausar()
        return
    
    # Save changes / Guardar cambios
    escribir_csv(ARCHIVO_ARTEFACTOS, artefactos, COLUMNAS_ARTEFACTOS)
    
    # Pause / Pausar
    pausar()


def menu_artefactos():
    """
    Display the artifacts management menu
    Mostrar el menú de gestión de artefactos
    
    Returns:
        User's menu choice / Elección de menú del usuario
    """
    # Show menu / Mostrar menú
    print("\n" + "="*60)
    print("[ARTIFACTS] ARTIFACT MANAGEMENT / GESTIÓN DE ARTEFACTOS")
    print("="*60)
    
    print("\n1. Register new artifact / Registrar nuevo artefacto")
    print("2. List all artifacts / Listar todos los artefactos")
    print("3. Search artifact / Buscar artefacto")
    print("4. Classify by criteria / Clasificar por criterios")
    print("5. Show statistics / Mostrar estadísticas")
    print("6. Delete artifact / Eliminar artefacto")
    print("0. Return to main menu / Regresar al menú principal")
    
    # Get choice / Obtener elección
    opcion = input("\n[>] Select option / Seleccione opción: ").strip()
    
    return opcion
