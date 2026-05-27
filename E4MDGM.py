#MDGM
#Tuplas en Python

from colorama import init, Fore, Back, Style
init()

import pyfiglet
# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(Fore.CYAN + titulo + Style.RESET_ALL)

# Definimos tuplas con los nombres de empleados presentes por día
lunes = ("Melody", "Mario", "Edder")
martes = ("Melody", "Abigail", "Mario")
miercoles = ("Flor", "Mario", "Flor")
jueves = ("Melody", "Edder", "Abigail")
viernes = ("Mario", "Flor", "Abigail")

# Solicitamos al usuario el nombre del empleado a revisar
nombre = input(Fore.MAGENTA + "\n📋 Ingrese el nombre del empleado para revisar su asistencia: ")

# Inicializamos el contador de días presente
presente = 0

# Verificamos si el empleado estuvo presente cada día
if nombre in lunes:
    presente += 1

if nombre in martes:
    presente += 1

if nombre in miercoles:
    presente += 1

if nombre in jueves:
    presente += 1

if nombre in viernes:
    presente += 1

# Mostramos cuántos días asistió el empleado
print(Fore.MAGENTA + f"📝 {nombre} asistió {presente} días esta semana.")

