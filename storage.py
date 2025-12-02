"""
storage.py - Data Persistence Module / Módulo de Persistencia de Datos
This module handles all CSV file operations for the Galactic Library system
Este módulo maneja todas las operaciones de archivos CSV para el sistema de Biblioteca Galáctica
"""

import csv  # Import CSV library / Importar librería CSV
import os   # Import OS library for file operations / Importar librería OS para operaciones de archivos


def leer_csv(nombre_archivo):
    """
    Read a CSV file and return its contents as a list of dictionaries
    Leer un archivo CSV y devolver su contenido como una lista de diccionarios
    
    Args:
        nombre_archivo: Name of the CSV file to read / Nombre del archivo CSV a leer
    
    Returns:
        List of dictionaries, each representing a row / Lista de diccionarios, cada uno representa una fila
    """
    # Check if the file exists / Verificar si el archivo existe
    if not os.path.exists(nombre_archivo):
        # If file doesn't exist, return empty list / Si el archivo no existe, devolver lista vacía
        return []
    
    datos = []  # Initialize empty list to store data / Inicializar lista vacía para almacenar datos
    
    try:
        # Open the file in read mode with UTF-8 encoding / Abrir el archivo en modo lectura con codificación UTF-8
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            # Create a CSV reader that returns dictionaries / Crear un lector CSV que devuelve diccionarios
            lector = csv.DictReader(archivo)
            
            # Iterate through each row in the CSV / Iterar a través de cada fila en el CSV
            for fila in lector:
                # Add each row (as dictionary) to our list / Agregar cada fila (como diccionario) a nuestra lista
                datos.append(fila)
                
    except Exception as e:
        # If any error occurs, print it / Si ocurre algún error, imprimirlo
        print(f"[ERROR] Error reading file / Error leyendo archivo: {e}")
        
    # Return the list of data (empty if error or no data) / Devolver la lista de datos (vacía si hay error o no hay datos)
    return datos


def escribir_csv(nombre_archivo, datos, columnas):
    """
    Write data to a CSV file, overwriting existing content
    Escribir datos a un archivo CSV, sobrescribiendo el contenido existente
    
    Args:
        nombre_archivo: Name of the CSV file / Nombre del archivo CSV
        datos: List of dictionaries to write / Lista de diccionarios a escribir
        columnas: List of column names / Lista de nombres de columnas
    """
    try:
        # Open file in write mode (overwrites existing content) / Abrir archivo en modo escritura (sobrescribe contenido)
        with open(nombre_archivo, 'w', encoding='utf-8', newline='') as archivo:
            # Create a CSV writer with dictionary support / Crear un escritor CSV con soporte de diccionarios
            escritor = csv.DictWriter(archivo, fieldnames=columnas)
            
            # Write the header row / Escribir la fila de encabezados
            escritor.writeheader()
            
            # Write all data rows / Escribir todas las filas de datos
            escritor.writerows(datos)
            
        # Success message / Mensaje de éxito
        print("[OK] Data saved successfully / Datos guardados exitosamente")
        
    except Exception as e:
        # Error handling / Manejo de errores
        print(f"[ERROR] Error writing file / Error escribiendo archivo: {e}")


def agregar_a_csv(nombre_archivo, nuevo_registro, columnas):
    """
    Append a new record to an existing CSV file
    Agregar un nuevo registro a un archivo CSV existente
    
    Args:
        nombre_archivo: Name of the CSV file / Nombre del archivo CSV
        nuevo_registro: Dictionary with the new record / Diccionario con el nuevo registro
        columnas: List of column names / Lista de nombres de columnas
    """
    try:
        # Check if file exists to determine if we need headers / Verificar si el archivo existe para determinar si necesitamos encabezados
        archivo_existe = os.path.exists(nombre_archivo)
        
        # Open file in append mode / Abrir archivo en modo agregar
        with open(nombre_archivo, 'a', encoding='utf-8', newline='') as archivo:
            # Create dictionary writer / Crear escritor de diccionarios
            escritor = csv.DictWriter(archivo, fieldnames=columnas)
            
            # If file is new, write header first / Si el archivo es nuevo, escribir encabezado primero
            if not archivo_existe:
                escritor.writeheader()
            
            # Write the new record / Escribir el nuevo registro
            escritor.writerow(nuevo_registro)
            
        # Success message / Mensaje de éxito
        print("[OK] Record added successfully / Registro agregado exitosamente")
        
    except Exception as e:
        # Error handling / Manejo de errores
        print(f"[ERROR] Error adding record / Error agregando registro: {e}")


def actualizar_csv(nombre_archivo, datos_actualizados, columnas):
    """
    Update CSV file with modified data
    Actualizar archivo CSV con datos modificados
    
    This is essentially the same as escribir_csv but with a clearer name
    Esto es esencialmente lo mismo que escribir_csv pero con un nombre más claro
    """
    # Just call the write function / Simplemente llamar la función de escritura
    escribir_csv(nombre_archivo, datos_actualizados, columnas)
