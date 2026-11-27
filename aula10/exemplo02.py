def dobro (x):
    r = x * 2
    return r 

def triplo (x):
    r = x * 3
    return r

def quadrado (x):
    r = x ** 2
    return r


valor = float(input('informe os número: '))

print("""
[2] - Dobro 
[3] - Triplo
[4] - Quadrado
""")

opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(valor)
        #print(f'O dobro é {resultado_dobro}')

    case 3:
        resultado = triplo(valor)
        #print(f'O triplo é {resultado_triplo}')

    case 4:
       resultado = quadrado(valor)
       #print(f'O quadrado é {resultado_quadrado}')

    case _:
        resultado = 'Opção inválida'
        #print('Opção inválida!')



print(f'Resultado: {resultado}')


