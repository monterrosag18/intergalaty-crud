
# Import authentication module / Importar módulo de autenticación
from auth import iniciar_sesion

# Import visitor management module / Importar módulo de gestión de visitantes
from visitors import menu_visitantes, registrar_visitante, listar_visitantes, buscar_visitante
from visitors import actualizar_estado_visitante, eliminar_visitante, mostrar_estadisticas_visitantes

# Import artifact management module / Importar módulo de gestión de artefactos
from artifacts import menu_artefactos, registrar_artefacto, listar_artefactos, buscar_artefacto
from artifacts import mostrar_clasificacion_artefactos, mostrar_estadisticas_artefactos, eliminar_artefacto

# Import utility functions / Importar funciones utilitarias
from utils import limpiar_pantalla, pausar


def mostrar_bienvenida():
    """
    Display welcome screen with ASCII art
    Mostrar pantalla de bienvenida con arte ASCII
    """
    # Clear screen for better presentation / Limpiar pantalla para mejor presentación
    limpiar_pantalla()
    
    # Display welcome banner / Mostrar banner de bienvenida
    print("=" * 70)
    print("""
    ░██████╗░░█████╗░██╗░░░░░░█████╗░░█████╗░████████╗██╗░█████╗░
    ██╔════╝░██╔══██╗██║░░░░░██╔══██╗██╔══██╗╚══██╔══╝██║██╔══██╗
    ██║░░██╗░███████║██║░░░░░███████║██║░░╚═╝░░░██║░░░██║██║░░╚═╝
    ██║░░╚██╗██╔══██║██║░░░░░██╔══██║██║░░██╗░░░██║░░░██║██║░░██╗
    ╚██████╔╝██║░░██║███████╗██║░░██║╚█████╔╝░░░██║░░░██║╚█████╔╝
    ░╚═════╝░╚═╝░░╚═╝╚══════╝╚═╝░░╚═╝░╚════╝░░░░╚═╝░░░╚═╝░╚════╝░
    """)
    print("           ██╗░░░░░██╗██████╗░██████╗░░█████╗░██████╗░██╗░░░██╗")
    print("           ██║░░░░░██║██╔══██╗██╔══██╗██╔══██╗██╔══██╗╚██╗░██╔╝")
    print("           ██║░░░░░██║██████╦╝██████╔╝███████║██████╔╝░╚████╔╝░")
    print("           ██║░░░░░██║██╔══██╗██╔══██╗██╔══██║██╔══██╗░░╚██╔╝░░")
    print("           ███████╗██║██████╦╝██║░░██║██║░░██║██║░░██║░░░██║░░░")
    print("           ╚══════╝╚═╝╚═════╝░╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚═╝░░░╚═╝░░░")
    print("=" * 70)
    print("\n            KEEPER - Intergalactic File Management System")
    print("           GUARDIÁN - Sistema de Gestión de Archivos Interplanetarios")
    print("\n                        Year 2487 / Año 2487")
    print("                   Intergalactic Federation / Federación Intergaláctica")
    print("=" * 70)


def mostrar_menu_principal():
    """
    Display the main menu of the system
    Mostrar el menú principal del sistema
    
    Returns:
        User's menu choice / Elección de menú del usuario
    """
    # Show main menu header / Mostrar encabezado del menú principal
    print("\n" + "="*70)
    print("[MENU] MAIN MENU / MENÚ PRINCIPAL")
    print("="*70)
    
    # Display menu options / Mostrar opciones del menú
    print("\n1.  Visitor Management / Gestión de Visitantes")
    print("2.  Artifact Management / Gestión de Artefactos")
    print("3.  System Information / Información del Sistema")
    print("0.  Exit System / Salir del Sistema")
    
    # Get user input / Obtener entrada del usuario
    opcion = input("\n[>] Select an option / Seleccione una opción: ").strip()
    
    # Return the choice / Devolver la elección
    return opcion


def mostrar_informacion_sistema():
    """
    Display system information and credits
    Mostrar información del sistema y créditos
    """
    # Clear screen / Limpiar pantalla
    limpiar_pantalla()
    
    # Show system info / Mostrar información del sistema
    print("\n" + "="*70)
    print("[INFO] SYSTEM INFORMATION / INFORMACIÓN DEL SISTEMA")
    print("="*70)
    
    print("\n[*] System Name / Nombre del Sistema:")
    print("   Galactic Library Keeper")
    
    print("\n[*] Version / Versión:")
    print("   1.0.0 - Year 2487")
    
    print("\n[*] Purpose / Propósito:")
    print("   Manage visitors and artifacts across intergalactic space stations")
    print("   Gestionar visitantes y artefactos a través de estaciones espaciales intergalácticas")
    
    print("\n[*] Features / Características:")
    print("   [OK] Persistent data storage using CSV files")
    print("   [OK] Almacenamiento persistente de datos usando archivos CSV")
    print("   [OK] Secure admin authentication with recursive retry")
    print("   [OK] Autenticación segura de administrador con reintento recursivo")
    print("   [OK] Complete CRUD operations for visitors and artifacts")
    print("   [OK] Operaciones CRUD completas para visitantes y artefactos")
    print("   [OK] Advanced statistics and filtering")
    print("   [OK] Estadísticas avanzadas y filtrado")
    
    print("\n[*] Data Collections Used / Colecciones de Datos Usadas:")
    print("   [LIST] Lists - For loading and processing data / Para cargar y procesar datos")
    print("   [DICT] Dictionaries - For representing records / Para representar registros")
    print("   [TUPLE] Tuples - For immutable display / Para visualización inmutable")
    print("   [SET] Sets - For unique ID management / Para gestión de IDs únicos")
    
    print("\n[*] Developer / Desarrollador:")
    print("   Intergalactic Federation IT Department")
    print("   Departamento de TI de la Federación Intergaláctica")
    
    print("\n" + "=" * 70)
    
    # Pause before returning / Pausar antes de regresar
    pausar()


def ejecutar_menu_visitantes():
    """
    Execute the visitors menu loop
    Ejecutar el bucle del menú de visitantes
    """
    # Infinite loop for the visitors menu / Bucle infinito para el menú de visitantes
    while True:
        # Clear screen / Limpiar pantalla
        limpiar_pantalla()
        
        # Show menu and get choice / Mostrar menú y obtener elección
        opcion = menu_visitantes()
        
        # Execute based on choice / Ejecutar basándose en la elección
        if opcion == '1':
            # Register new visitor / Registrar nuevo visitante
            registrar_visitante()
            
        elif opcion == '2':
            # List all visitors / Listar todos los visitantes
            listar_visitantes()
            
        elif opcion == '3':
            # Search visitor / Buscar visitante
            buscar_visitante()
            
        elif opcion == '4':
            # Update visitor status / Actualizar estado de visitante
            actualizar_estado_visitante()
            
        elif opcion == '5':
            # Delete visitor / Eliminar visitante
            eliminar_visitante()
            
        elif opcion == '6':
            # Show statistics / Mostrar estadísticas
            mostrar_estadisticas_visitantes()
            
        elif opcion == '0':
            # Return to main menu / Regresar al menú principal
            break
            
        else:
            # Invalid option / Opción inválida
            print("\n[ERROR] Invalid option / Opción inválida")
            pausar()


def ejecutar_menu_artefactos():
    """
    Execute the artifacts menu loop
    Ejecutar el bucle del menú de artefactos
    """
    # Infinite loop for artifacts menu / Bucle infinito para menú de artefactos
    while True:
        # Clear screen / Limpiar pantalla
        limpiar_pantalla()
        
        # Show menu and get choice / Mostrar menú y obtener elección
        opcion = menu_artefactos()
        
        # Execute based on choice / Ejecutar basándose en la elección
        if opcion == '1':
            # Register new artifact / Registrar nuevo artefacto
            registrar_artefacto()
            
        elif opcion == '2':
            # List all artifacts / Listar todos los artefactos
            listar_artefactos()
            
        elif opcion == '3':
            # Search artifact / Buscar artefacto
            buscar_artefacto()
            
        elif opcion == '4':
            # Classify by criteria (uses **kwargs) / Clasificar por criterios (usa **kwargs)
            mostrar_clasificacion_artefactos()
            
        elif opcion == '5':
            # Show statistics / Mostrar estadísticas
            mostrar_estadisticas_artefactos()
            
        elif opcion == '6':
            # Delete artifact / Eliminar artefacto
            eliminar_artefacto()
            
        elif opcion == '0':
            # Return to main menu / Regresar al menú principal
            break
            
        else:
            # Invalid option / Opción inválida
            print("\n[ERROR] Invalid option / Opción inválida")
            pausar()


def main():
    """
    Main function - Entry point of the application
    Función principal - Punto de entrada de la aplicación
    
    This function controls the entire flow of the program
    Esta función controla todo el flujo del programa
    """
    # Show welcome screen / Mostrar pantalla de bienvenida
    mostrar_bienvenida()
    
    # Wait for user to continue / Esperar a que el usuario continúe
    pausar()
    
    # Start authentication process / Iniciar proceso de autenticación
    # This uses RECURSIVE login function / Esto usa función de login RECURSIVA
    if not iniciar_sesion():
        # If login fails, exit the program / Si el login falla, salir del programa
        print("\n[DENIED] System access denied. Shutting down...")
        print("[DENIED] Acceso al sistema denegado. Cerrando sistema...")
        return  # Exit the main function / Salir de la función principal
    
    # Main program loop / Bucle principal del programa
    # This loop continues until the user chooses to exit
    # Este bucle continúa hasta que el usuario elija salir
    while True:
        # Clear screen for clean menu display / Limpiar pantalla para visualización limpia del menú
        limpiar_pantalla()
        
        # Show main menu and get user choice / Mostrar menú principal y obtener elección del usuario
        opcion = mostrar_menu_principal()
        
        # Process user's choice / Procesar la elección del usuario
        if opcion == '1':
            # Execute visitor management submenu / Ejecutar submenú de gestión de visitantes
            ejecutar_menu_visitantes()
            
        elif opcion == '2':
            # Execute artifact management submenu / Ejecutar submenú de gestión de artefactos
            ejecutar_menu_artefactos()
            
        elif opcion == '3':
            # Show system information / Mostrar información del sistema
            mostrar_informacion_sistema()
            
        elif opcion == '0':
            # Exit the system / Salir del sistema
            limpiar_pantalla()
            print("\n" + "="*70)
            print("[BYE] Thank you for using Galactic Library Keeper!")
            print("[BYE] ¡Gracias por usar Galactic Library Keeper!")
            print("\n[SYSTEM] May the stars guide your journey...")
            print("[SYSTEM] Que las estrellas guíen tu camino...")
            print("="*70 + "\n")
            break  # Exit the while loop / Salir del bucle while
            
        else:
            # Invalid option / Opción inválida
            print("\n[ERROR] Invalid option. Please try again.")
            print("[ERROR] Opción inválida. Por favor intente de nuevo.")
            pausar()


# This is the entry point when the script is run directly
# Este es el punto de entrada cuando el script se ejecuta directamente
# The __name__ variable equals "__main__" only when this file is run directly
# La variable __name__ es igual a "__main__" solo cuando este archivo se ejecuta directamente
if __name__ == "__main__":
    # Call the main function to start the application
    # Llamar a la función principal para iniciar la aplicación
    main()
