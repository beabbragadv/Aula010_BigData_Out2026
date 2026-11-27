import random #Numeros Aleatórios
import subprocess #Processos
from auxiliar.funcoes import dobro, triplo, quadrado

# def dobro (x):
#     r = x * 2
#     return r 

# def triplo (x):
#     r = x * 3
#     return r

# def quadrado (x):
#     r = x ** 2
#     return r


subprocess.run('cls', shell=True )
valor = random.randint(10, 100)

print("""
[2] - Dobro 
[3] - Triplo
[4] - Quadrado
""")

opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(valor)
       

    case 3:
        resultado = triplo(valor)
        

    case 4:
       resultado = quadrado(valor)
       

    case _:
        resultado = 'Opção inválida'
    



print(f'Resultado: {resultado}')