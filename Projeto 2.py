# Projeto simples de compra de supermercado

compra = input('Deseja continuar a compra (S/N): ').upper()
itens = 0
valor_total = 0
while compra == 'S':
    produto = input('Qual produto você deseja comprar? ')
    valor = float(input('Qual o valor desse produto? '))
    itens +=1
    valor_total += valor
    compra = input('Deseja continuar a compra (S/N): ').upper()
print(f'Valor total = R${valor_total:.2f} e a qauntidade de intens é = {itens}')
print('Compra finalizada')
