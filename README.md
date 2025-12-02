# Galactic Library Keeper
## Sistema de Gestión de Archivos Interplanetarios

---

## Qué es este proyecto

En el año 2487, la Federación Intergaláctica necesita un sistema para gestionar visitantes y artefactos en sus estaciones espaciales. El problema es que las terminales antiguas pierden todos los datos cuando se apagan. 

Este proyecto soluciona eso con un software de consola en Python que guarda toda la información en archivos CSV, así que aunque reinicies la máquina, los datos permanecen seguros.

---

## ✨ Características Principales

---

## Características principales

Este sistema te permite:
- Iniciar sesión de forma segura con validación recursiva
- Registrar y gestionar visitantes intergalácticos de diferentes especies
- Administrar artefactos encontrados en misiones espaciales
- Ver estadísticas detalladas sobre visitantes y artefactos
- Filtrar información con criterios flexibles
- Todo en una interfaz bilingüe (español/inglés)

```
monterrosa/
├── main.py              - Programa principal con menús
├── auth.py              - Sistema de login
├── storage.py           - Lectura y escritura de archivos CSV
├── visitors.py          - Gestión de visitantes
├── artifacts.py         - Gestión de artefactos
├── utils.py             - Funciones auxiliares
├── admin_access.csv     - Credenciales de acceso
├── visitantes.csv       - Datos de visitantes
└── artefactos.csv       - Datos de artefactos
```

---

## Cómo ejecutarlo

Solo necesitas Python 3.7 o superior. No hay que instalar nada más porque usa solo librerías estándar.eren librerías externas (solo módulos estándar)

### Ejecución

```bash
# Navegar al directorio del proyecto
cd /home/cohorte4/monterrosa

# Ejecutar el programa
python3 main.py
```bash
cd /home/cohorte4/monterrosa
python3 main.py
```

Para entrar al sistema usa estas credenciales:
- Usuario: `admin2487`
- Contraseña: `GalacticKey!2487`

---

## Conceptos de Python implementados

### Colecciones (las 4 principales)

**Listas:** Se usan para cargar todos los registros desde los archivos CSV. Por ejemplo, cuando lees el archivo de visitantes, obtienes una lista con todos los datos.

**Diccionarios:** Cada visitante o artefacto se representa como un diccionario. Es como una ficha con campos específicos:
```python
visitante = {
    'id': 'V001',
    'nombre': 'Commander Zara',
    'especie': 'Humano',
    'estado': 'Activo'
}
```

**Tuplas:** Cuando mostramos los datos en pantalla, los convertimos a tuplas para que no se puedan modificar accidentalmente. Es una medida de seguridad para la visualización.

**Sets:** Para asegurar que cada ID sea único. Un set no permite duplicados, así que es perfecto para validar que no haya IDs repetidos antes de crear uno nuevo.

### Funciones con *args

Hay funciones que pueden recibir cualquier cantidad de argumentos. Por ejemplo:

```python
def mostrar_mensaje(*args, separador=" | "):
    mensaje_completo = separador.join(str(arg) for arg in args)
    print(mensaje_completo)
```

Puedes llamarla con 2, 3, 10 argumentos... los que quieras.

### Funciones con **kwargs

Estas aceptan argumentos con nombre de forma flexible. La función de clasificar artefactos es el mejor ejemplo:

```python
def clasificar_artefactos_por_rareza(**kwargs):
    # Puede filtrar por rareza, estatus, o ambos
    # kwargs es como un diccionario de filtros
    pass
```

Puedes llamarla así: `clasificar(rareza="Alto")` o así: `clasificar(rareza="Alto", estatus="Almacenado")`. Es súper flexible.

### Recursión

El login usa recursión para dar 3 intentos. Si fallas, la función se llama a sí misma pero con un intento menos:

```python
def login_recursivo(intentos=3):
    if intentos == 0:
        return False  # Se acabaron los intentos
    
    # Pedir usuario y contraseña
    if credenciales_correctas:
        return True
    else:
        return login_recursivo(intentos - 1)  # Intenta de nuevo
```

También hay recursión para generar IDs únicos. La función se llama a sí misma hasta encontrar un ID que no exista.

---

## Cómo funciona la persistencia de datos

Todo se guarda en archivos CSV:

1. Cuando registras algo nuevo, se agrega una línea al archivo
2. Cuando consultas información, se lee del archivo
3. Cuando actualizas algo, se reescribe el archivo con los cambios
4. Los archivos quedan en el disco, así que sobreviven cualquier reinicio

Es simple pero efectivo. Además, puedes abrir los CSV con Excel o cualquier editor de texto para ver los datos directamente.

---

## Funcionalidades principales

### Gestión de Visitantes
- Registrar nuevo visitante (el ID se genera automáticamente)
- Ver lista completa de visitantes
- Buscar un visitante específico por ID
- Cambiar el estado (Activo/Retirado)
- Marcar como eliminado (no borra realmente, solo cambia el estado)
- Ver estadísticas: cuántos hay de cada especie, cuántos activos vs retirados, etc.

### Gestión de Artefactos
- Registrar artefactos con niveles de rareza
- Ver todos los artefactos registrados
- Buscar por código
- Clasificar usando filtros flexibles (aquí brilla el **kwargs)
- Ver estadísticas de distribución
- Marcar como destruido

---

## Decisiones de diseño importantes

**¿Por qué no borrar realmente los registros?**

Cuando "eliminas" algo, en realidad solo cambio su estado a "Eliminado" o "Destruido". Así mantengo el historial completo y puedo hacer auditorías si hace falta. Es más seguro y profesional.

**¿Por qué CSV y no una base de datos SQL?**

Porque el proyecto pide persistencia básica y CSV es:
- Simple de entender
- No necesita instalar nada adicional
- Fácil de revisar y editar manualmente si hace falta
- Portable (funciona en cualquier computadora)

---

## Ejemplo rápido de uso

Imagina que quieres registrar un nuevo visitante:

1. Ejecutas el programa y te logueas
2. Entras al menú de visitantes (opción 1)
3. Eliges "Registrar nuevo visitante"
4. El sistema te da un ID automático (V004, por ejemplo)
5. Escribes el nombre del visitante
6. Eliges la especie de una lista
7. Listo, ya queda guardado en visitantes.csv

Si quieres ver estadísticas:
1. En el menú de visitantes, opción 6
2. El sistema te muestra cuántos visitantes hay, cuántos de cada especie, cuántos activos, etc.
3. Usa diccionarios para contar y sets para especies únicas

---

## Lo que aprendí haciendo este proyecto

Este proyecto demuestra varios conceptos importantes de Python:

- Organizar código en múltiples archivos (modularización)
- Usar las 4 colecciones principales de forma apropiada
- Trabajar con argumentos variables (*args y **kwargs)
- Entender y aplicar recursión de forma práctica
- Manejar archivos y persistencia de datos
- Diseñar una interfaz de usuario amigable
- Pensar en la integridad de los datos (soft delete, validaciones)

---

## Posibles mejoras futuras

Si tuviera más tiempo, agregaría:
- Encriptación para las contraseñas
- Exportar reportes en PDF
- Sistema de logs para saber quién hizo qué
- Búsqueda más avanzada con múltiples criterios
- Backup automático de los datos
- Tal vez una interfaz gráfica
- Migrar a una base de datos SQL real

---

## Créditos

**Proyecto:** Galactic Library Keeper  
**Contexto:** Sistema para la Federación Intergaláctica (año 2487)  
**Propósito:** Ejercicio educativo de Python con persistencia de datos  

**Tecnologías:** Python 3.7+, CSV, funciones recursivas, colecciones nativas  

---

**Hecho por:** Carlos Andrés Monterrosa Gallego  
**Desarrollador Full Stack** | RIWI

---

*Que las estrellas guíen tu camino - May the stars guide your journey*

---
---

# ENGLISH

---
---

# Galactic Library Keeper
## Interplanetary Archive Management System

---

## What is this project

In the year 2487, the Intergalactic Federation needs a system to manage visitors and artifacts at their space stations. The problem is that old terminals lose all data when they shut down.

This project solves that with a Python console software that saves all information in CSV files, so even if you restart the machine, the data remains safe.

---

## Main features

This system allows you to:
- Log in securely with recursive validation
- Register and manage intergalactic visitors from different species
- Manage artifacts found in space missions
- View detailed statistics about visitors and artifacts
- Filter information with flexible criteria
- Everything in a bilingual interface (Spanish/English)

The best part is that all information is automatically saved in CSV files, so nothing is lost.

---

## Project structure

```
monterrosa/
├── main.py              - Main program with menus
├── auth.py              - Login system
├── storage.py           - CSV file reading and writing
├── visitors.py          - Visitor management
├── artifacts.py         - Artifact management
├── utils.py             - Helper functions
├── admin_access.csv     - Access credentials
├── visitantes.csv       - Visitor data
└── artefactos.csv       - Artifact data
```

---

## How to run it

You only need Python 3.7 or higher. No need to install anything else because it only uses standard libraries.

```bash
cd /home/cohorte4/monterrosa
python3 main.py
```

To enter the system use these credentials:
- Username: `admin2487`
- Password: `GalacticKey!2487`

---

## Python concepts implemented

### Collections (the 4 main ones)

**Lists:** Used to load all records from CSV files. For example, when you read the visitors file, you get a list with all the data.

**Dictionaries:** Each visitor or artifact is represented as a dictionary. It's like a card with specific fields:
```python
visitor = {
    'id': 'V001',
    'nombre': 'Commander Zara',
    'especie': 'Human',
    'estado': 'Active'
}
```

**Tuples:** When we display data on screen, we convert them to tuples so they can't be modified accidentally. It's a security measure for visualization.

**Sets:** To ensure each ID is unique. A set doesn't allow duplicates, so it's perfect for validating that there are no repeated IDs before creating a new one.

### Functions with *args

There are functions that can receive any number of arguments. For example:

```python
def mostrar_mensaje(*args, separador=" | "):
    mensaje_completo = separador.join(str(arg) for arg in args)
    print(mensaje_completo)
```

You can call it with 2, 3, 10 arguments... as many as you want.

### Functions with **kwargs

These accept named arguments flexibly. The artifact classification function is the best example:

```python
def clasificar_artefactos_por_rareza(**kwargs):
    # Can filter by rarity, status, or both
    # kwargs is like a dictionary of filters
    pass
```

You can call it like this: `clasificar(rareza="High")` or like this: `clasificar(rareza="High", estatus="Stored")`. It's super flexible.

### Recursion

The login uses recursion to give 3 attempts. If you fail, the function calls itself but with one less attempt:

```python
def login_recursivo(intentos=3):
    if intentos == 0:
        return False  # Attempts ran out
    
    # Request username and password
    if credenciales_correctas:
        return True
    else:
        return login_recursivo(intentos - 1)  # Try again
```

There's also recursion to generate unique IDs. The function calls itself until it finds an ID that doesn't exist.

---

## How data persistence works

Everything is saved in CSV files:

1. When you register something new, a line is added to the file
2. When you query information, it's read from the file
3. When you update something, the file is rewritten with the changes
4. Files remain on disk, so they survive any restart

It's simple but effective. Plus, you can open the CSVs with Excel or any text editor to see the data directly.

---

## Main functionalities

### Visitor Management
- Register new visitor (ID is generated automatically)
- View complete list of visitors
- Search for a specific visitor by ID
- Change status (Active/Retired)
- Mark as deleted (doesn't actually delete, just changes status)
- View statistics: how many of each species, how many active vs retired, etc.

### Artifact Management
- Register artifacts with rarity levels
- View all registered artifacts
- Search by code
- Classify using flexible filters (this is where **kwargs shines)
- View distribution statistics
- Mark as destroyed

---

## Important design decisions

**Why not actually delete records?**

When you "delete" something, I actually just change its status to "Deleted" or "Destroyed". This way I maintain complete history and can do audits if needed. It's safer and more professional.

**Why CSV and not a SQL database?**

Because the project requires basic persistence and CSV is:
- Simple to understand
- Doesn't need to install anything additional
- Easy to review and edit manually if needed
- Portable (works on any computer)

---

## Quick usage example

Imagine you want to register a new visitor:

1. Run the program and log in
2. Enter the visitor menu (option 1)
3. Choose "Register new visitor"
4. The system gives you an automatic ID (V004, for example)
5. Enter the visitor's name
6. Choose the species from a list
7. Done, it's saved in visitantes.csv

If you want to view statistics:
1. In the visitor menu, option 6
2. The system shows you how many visitors there are, how many of each species, how many active, etc.
3. Uses dictionaries to count and sets for unique species

---

## What I learned making this project

This project demonstrates several important Python concepts:

- Organizing code in multiple files (modularization)
- Using the 4 main collections appropriately
- Working with variable arguments (*args and **kwargs)
- Understanding and applying recursion practically
- Handling files and data persistence
- Designing a user-friendly interface
- Thinking about data integrity (soft delete, validations)

---

## Possible future improvements

If I had more time, I would add:
- Encryption for passwords
- Export reports in PDF
- Log system to know who did what
- More advanced search with multiple criteria
- Automatic data backup
- Maybe a graphical interface
- Migrate to a real SQL database

---

## Credits

**Project:** Galactic Library Keeper  
**Context:** System for the Intergalactic Federation (year 2487)  
**Purpose:** Python educational exercise with data persistence  

**Technologies:** Python 3.7+, CSV, recursive functions, native collections  

---

**Made by:** Carlos Andrés Monterrosa Gallego  
**Full Stack Developer** | RIWI

---

*Que las estrellas guíen tu camino - May the stars guide your journey*