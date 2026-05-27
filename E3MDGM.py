#MDGM
#Tuplas en Python

from colorama import init, Fore, Back, Style
init()

import pyfiglet

titulo = pyfiglet.figlet_format("INTELAF")
print(Fore.CYAN + titulo + Style.RESET_ALL)

# Tupla que contiene los salarios de los empleados
salarios = (5500, 6200, 4800, 7100, 5900)

# Inicializamos la suma total
total = 0

#Generar el texto en forma de arte ASCII

#Recorremos la tupla y sumamos cada salario
for salario in salarios:
    total += salario

# Mostramos el total acumulado
print(Fore.MAGENTA + "\n 📊 Total de salarios a pagar este mes: Q", total)