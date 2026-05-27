#MDGM
#Tuplas en Python

from colorama import init, Fore, Back, Style
init()

import pyfiglet

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(Fore.CYAN + titulo + Style.RESET_ALL)

# Tupla que contiene las opciones del menú como pares (código, descripción)
menu_soporte = (
    ("1", "Ver tickets abiertos"),
    ("2", "Registrar nuevo ticket"),
    ("3", "Cerrar ticket"),
    ("4", "Salir del sistema")
)

# Título del sistema
print(Fore.MAGENTA + "\n🛠 Menú de Soporte Técnico")

# Mostramos cada opción usando un ciclo
for codigo, descripcion in menu_soporte:
    print(Fore.MAGENTA + f"{codigo}. {descripcion}")

# Iniciamos un bucle para que el usuario interactúe
while True:

    # Solicitamos una opción
    opcion = input(Fore.RED + "Seleccione una opción (1-4): ")

    # Evaluamos cada opción usando condicionales
    if opcion == "1":
        print(Fore.RED +"📂 Mostrando tickets abiertos...")

    elif opcion == "2":
        print(Fore.RED +"📝 Iniciando registro de nuevo ticket...")

    elif opcion == "3":
        print(Fore.RED +"✅ Ticket cerrado correctamente.")

    elif opcion == "4":
        print(Fore.RED +"👋 Saliendo del sistema. ¡Gracias!")
        break  # Salimos del bucle

    else:
        print(Fore.RED +"❌ Opción inválida. Intente nuevamente.")