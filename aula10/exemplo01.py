def calcula_bonus(v, s):
    b = v * 0.10
    s = s + b 
    return b, s


# Inicio do Código 
META = 12000

venda = float(input('Informe a venda do vendedor: '))
salario = float(input('Informe o salário: '))


if venda >= META:
    #chama a função p/ bônus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nValor do bônus R$: {bonus}')
    print(f'Salário com bônus R$:{novo_salario}')
    
    
else:
    print('Sem bônus')
    print(f'Sálario R$: {salario}')