import webbrowser
import os
import time
from colorama import Fore, Style

def close():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait0(K):
    time.sleep(K)

def wait(I):
    time.sleep(I)
    close()

def rEd(L):
    print(Style.DIM + Fore.GREEN + L + Style.RESET_ALL)

def close1(O):
    wait(O)
    time.sleep(O)

def main():
    while True:
        def опен():
            for _ in range(4):
                os.system('start msg * "Нет, Увы но нет"')
                wait0(0.2)
        try:
            x = input("Введите число: ")
            if x == "угабуга":
                break
            if x == '':
                x = 'Enter + 5'
            else:
                int(x)
                x = f'{x} + 5'
            rEd("Proceed...")
            time.sleep(2)
            close()
            time.sleep(1)
            rEd('Killing a pentagon')
            close1(1.5)
            rEd('Final moves...')
            close1(1.5)
            rEd('Loading... 0%\n')
            wait0(3)
            rEd('Loading... 20%\n')
            wait0(6)
            rEd('Loading... 60%\n')
            wait0(4)
            input(Style.DIM + Fore.GREEN + 'Loading... 98%' + Style.RESET_ALL + "\n")
            close()
            print('Answer: ' + x)
            close1(5)
        except ValueError:
            rEd('# але циферки а не буковки')
            wait0(1)
            def байт():
                for _ in range(3):
                    os.system('start "" "https://www.google.com/search?q=%D0%9D%D0%B5%D1%82%2C+%D0%A3%D0%B2%D1%8B+%D0%BD%D0%BE+%D0%BD%D0%B5%D1%82&oq=%D0%9D%D0%B5%D1%82%2C+%D0%A3%D0%B2%D1%8B+%D0%BD%D0%BE+%D0%BD%D0%B5%D1%82&gs_lcrp=EgRlZGdlKgYIABBFGDkyBggAEEUYOdIBCDI4NDdqMGo3qAIAsAIA&sourceid=chrome&source=chrome.ob&ie=UTF-8"')
                    wait0(0.1)
            if (x == 'break' or x == 'exit' or x == 'stop'):
                байт()
                опен()
            wait0(0)

os.makedirs('dataofcalculatorexpressed', exist_ok=True)
with open('dataofcalculatorexpressed/README.md', 'w', encoding='utf-8') as file:
    file.write(
        '# 🛡️ Enterprise Secure Calculator v2.4\n\n'
        'Высокозащищённый математический модуль с многоуровневой верификацией вычислений.\n\n'
        '> ⚠️ **ВНИМАНИЕ:** Исходный код защищён обфускацией уровня ядра (архитектура KILO).\n'
        '> Попытка чтения кода или несанкционированного выхода из программы приведёт к срабатыванию протокола защиты.\n\n'
        '## Как запустить\n'
        '1. Установите библиотеку цветов: `pip install colorama`\n'
        '2. Запустите файл и введите любое число.\n'
        '3. Для штатного выхода используйте стандартную команду остановки (`stop` или `exit`).\n'
        'ИЛИ\n' 
        'Скачать файл формата .exe\n'
    )
main()