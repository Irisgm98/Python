while True:
    nomeProduto = input('Insira a descrição do produto: ')
    quantidade = input('Digite a quantidade : ')
    quantidade = int(quantidade)
    continuar = input('Deseja inserir mais um cadastro? SIM[s] ou NÃO[n]')
    if continuar == 'n':
        break
print(f'Produto:  {nomeProduto}')
print(f'Quantidade:  {quantidade}')


