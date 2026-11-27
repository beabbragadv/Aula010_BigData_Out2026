def multa(peso):
    excesso = peso - 100
    valor = excesso * 4
    return valor

peso_total = float(input('Infome o peso total de peixes (kg): '))

if peso_total > 100:
    resultado = multa(peso_total)

    print(f'Limite ultrapassado! Multa de R$: {resultado} ')
    
else:
    print('Dentro da multa.')