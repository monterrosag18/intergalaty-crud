"""
auth.py - Authentication Module / Módulo de Autenticación
Handles admin login with recursive retry functionality
Maneja el inicio de sesión del administrador con funcionalidad de reintento recursiva
"""

from storage import leer_csv  # Import CSV reading function / Importar función de lectura CSV


def verificar_credenciales(username, password):
    """
    Verify admin credentials against the admin_access.csv file
    Verificar credenciales de administrador contra el archivo admin_access.csv
    
    Args:
        username: Admin username / Nombre de usuario del administrador
        password: Admin password / Contraseña del administrador
    
    Returns:
        True if credentials are valid, False otherwise / True si las credenciales son válidas, False de lo contrario
    """
    # Read admin data from CSV / Leer datos de administrador del CSV
    admins = leer_csv('admin_access.csv')
    
    # Loop through each admin record / Recorrer cada registro de administrador
    for admin in admins:
        # Check if username and password match / Verificar si usuario y contraseña coinciden
        if admin['username'] == username and admin['password'] == password:
            # Check if the role is SUPERADMIN / Verificar si el rol es SUPERADMIN
            if admin['role'] == 'SUPERADMIN':
                # Success! Return True / ¡Éxito! Devolver True
                return True
    
    # No match found, return False / No se encontró coincidencia, devolver False
    return False


def login_recursivo(intentos=3):
    """
    Recursive login function with limited attempts
    Función de inicio de sesión recursiva con intentos limitados
    
    This function calls itself recursively until login succeeds or attempts run out
    Esta función se llama a sí misma recursivamente hasta que el login tenga éxito o se acaben los intentos
    
    Args:
        intentos: Number of remaining attempts / Número de intentos restantes
    
    Returns:
        True if login successful, False if all attempts failed / True si login exitoso, False si fallaron todos los intentos
    """
    # Base case: no more attempts left / Caso base: no quedan más intentos
    if intentos == 0:
        # Print failure message / Imprimir mensaje de falla
        print("\n[DENIED] Maximum login attempts exceeded. Access DENIED.")
        print("[DENIED] Máximo de intentos excedido. Acceso DENEGADO.\n")
        # Return False to indicate failure / Devolver False para indicar falla
        return False
    
    # Show decorative header / Mostrar encabezado decorativo
    print("\n" + "="*60)
    print("[SYSTEM] GALACTIC LIBRARY KEEPER - ACCESS CONTROL")
    print("[SYSTEM] GUARDIÁN DE BIBLIOTECA GALÁCTICA - CONTROL DE ACCESO")
    print("="*60)
    
    # Show remaining attempts / Mostrar intentos restantes
    print(f"[KEY] Attempts remaining / Intentos restantes: {intentos}")
    
    # Get username input from user / Obtener entrada de nombre de usuario del usuario
    username = input("[USER] Admin ID / ID de Administrador: ").strip()
    
    # Get password input from user / Obtener entrada de contraseña del usuario
    password = input("[LOCK] Password / Contraseña: ").strip()
    
    # Verify the credentials / Verificar las credenciales
    if verificar_credenciales(username, password):
        # Success! Print welcome message / ¡Éxito! Imprimir mensaje de bienvenida
        print("\n[OK] Access GRANTED! Welcome, Commander.")
        print("[OK] Acceso CONCEDIDO! Bienvenido, Comandante.\n")
        # Return True to indicate success / Devolver True para indicar éxito
        return True
    else:
        # Failed attempt / Intento fallido
        print("\n[X] Invalid credentials. Access denied.")
        print("[X] Credenciales inválidas. Acceso denegado.")
        
        # Recursive call with one less attempt / Llamada recursiva con un intento menos
        # This is the RECURSIVE part - the function calls itself!
        # Esta es la parte RECURSIVA - ¡la función se llama a sí misma!
        return login_recursivo(intentos - 1)


def iniciar_sesion():
    """
    Main login function that starts the authentication process
    Función principal de login que inicia el proceso de autenticación
    
    Returns:
        True if authentication successful / True si la autenticación fue exitosa
    """
    # Call the recursive login with 3 attempts / Llamar al login recursivo con 3 intentos
    return login_recursivo(3)
