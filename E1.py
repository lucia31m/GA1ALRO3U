

from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo= pyfiglet.figlet_format("Andrea")
print(Fore.BLUE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Texto en color ROSA")

import random
lista_numeros = []

for indice in range(1, 11):
    lista_numeros.append(random.randint(1, 10))

for numero in lista_numeros:
    print(numero, " ", numero ** 2, "  ", numero ** 3)