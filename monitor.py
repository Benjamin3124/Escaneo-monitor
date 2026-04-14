import psutil
import os
import time
from colorama import Fore, Style, init

init(autoreset=True)

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_dashboard():
    while True:
        limpiar_pantalla()

        uso_cpu = psutil.cpu_percent(interval=1)
        memoria = psutil.virtual_memory()
        disco = psutil.disk_usage('/')

        print(f"{Fore.MAGENTA}=======================================")
        print(f"{Fore.RED}         [ MONITOR DE SISTEMA PRO - CHILE ]")
        print(f"{Fore.MAGENTA}======================================\n")

        color_cpu = Fore.GREEN if uso_cpu < 70 else Fore.RED
        print(f"{Fore.CYAN}CPU: {color_cpu}{uso_cpu}%")


        ram_usada = round(memoria.used / (1024**3), 2)
        ram_total = round(memoria.total / (1024**3), 2)
        print(f"{Fore.CYAN}RAM: {Fore.YELLOW}{ram_usada}GB / {ram_total}GB ({memoria.percent}%)")

        print(f"{Fore.CYAN}DISCO: {Fore.WHITE}{disco.percent}%  usado")

        print(f"\n{Fore.MAGENTA}------------------------------------------")
        print(f"{Fore.WHITE}Presiona Ctrl + C para salir.")

        time.sleep(1)


if __name__ == "__main__":
    try:
        mostrar_dashboard()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Saliendo del monitor...")