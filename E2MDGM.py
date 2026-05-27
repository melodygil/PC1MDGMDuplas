#MDGM
#Tuplas en Python

from colorama import init, Fore, Back, Style
init()

import pyfiglet

#Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(Fore.CYAN + titulo + Style.RESET_ALL)


#Creamos una tupla de tuplas, cada una con un nombre y precio de producto
productos= (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120),("Audifonos", 306), ("Camara web", 4400), ("Impresora", 980), ("Microfono", 250), ("Pasta termica", 71), ("Case de computadora", 685) )

#Mostramos titulo del listado
print(Fore.MAGENTA +"\n 💻 Lista de productos tecnologicos disponibles")

#Recorremos la tupla principal con un ciclo
for producto, precio in productos:
    #Imprimimos cada producto con su precio formateado
    print(f"- {producto}: Q{precio}" )