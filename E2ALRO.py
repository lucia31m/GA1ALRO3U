from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")

lista1 = []
lista2 = []

for indice in range(1, 6):
    lista1.append(input("Dame la cadena %d: " % indice ))
    lista2 = lista1[::-1]

for cadena in lista2:
    print(cadena)