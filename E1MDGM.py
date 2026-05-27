#MDGM
#Tuplas en Python

from colorama import init, Fore, Back, Style
init()

#Creamos una tupla con los nombres de empleados autorizados
empleados_autorizados= ("Ana", "Carlos", "Luis", "Marta", "Sofia", "Melody", "Flor", "Abigail", "Daniela", "Denise", "Max")

#mensaje de bienvenido al sistema
print(Fore.MAGENTA + "🔒 Veficacion de acceso al sistema"+ Style.RESET_ALL)

#Solicitamos el nombre del usuario
nombre = input(Fore.MAGENTA + "Ingrese su nombre: "+ Style.RESET_ALL)

#Verifiacamos si el nombre esta dentro de la tupla
if nombre in empleados_autorizados:
    #Si esta, damos acceso
    print(Fore.CYAN +f"✅ Acceso concedido a {nombre}"+ Style.RESET_ALL)
else:
    #Si no esta, denegamos acceso
    print(Fore.CYAN +"❌ Acceso denegado, Usuario no autorizado"+ Style.RESET_ALL)