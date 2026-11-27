#Importando Bibliotecas
import random
import subprocess 

def soma (x, y):
    r = x + y
    return r

def subtração (x, y):
    r = x - y 
    return r

def multiplicação (x, y):
    r = x * y
    return r

def divisão (x, y):
    r = x / y
    return r


# #Inicio 
# num1 = float(input('Informe o primeiro número: '))
# num2 = float(input('Informe o segundo número:'))


subprocess.run('cls, shell=True')
num1 = random.randint(10, 100)
num2 = random.randint(1, 10)
print(f'Número {num1} e número{num2}')

print("""
[1] - Soma
[2] - Subtração
[3] - Multiplicação
[4] - Divisão
""")

opcao = int(input('informe a opção: '))

match opcao:
    case 1: 
        resultado = soma(num1,num2)

    case 2:
        resultado = subtração(num1,num2)

    case 3:
        resultado = multiplicação(num1,num2)

    case 4:
        resultado = divisão(num1,num2)

    case _:
        resultado = 'Opção inválida'


print(f'Resultado: {resultado}')