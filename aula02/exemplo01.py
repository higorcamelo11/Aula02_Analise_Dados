import pandas as pd

df_vendas = pd.read_excel('vendas_roupas.xlsx')

print(f'\nTotal de peças vendidas: ')
print(df_vendas['Unidades Vendidas'].sum())

print(f'\nMédia dos preços dos produtos: ')
print(df_vendas['Preço por Unidade (R$)'].mean())

valor_maior = df_vendas['Faturamento Total (R$)'].max()
print(f'\nProduto com maior faturamento: ')
print(df_vendas[df_vendas['Faturamento Total (R$)'] == valor_maior][['Produto']])

valor_menor = df_vendas['Faturamento Total (R$)'].min()
print(f'\nProduto com menor faturamento: ')
print(df_vendas[df_vendas['Faturamento Total (R$)'] == valor_menor][['Produto']])

print(f'\nProdutos com baixa satisfação: ')
print(df_vendas[df_vendas['Satisfação'] == 'BAIXO'][['Produto']])

print('\nProdutos com satisfação muito alta:' )
print(df_vendas[df_vendas['Satisfação'] == 'MUITO ALTO'][['Produto']])

media_faturamento = df_vendas['Faturamento Total (R$)'].mean()
print('\nProdutos com faturamento acima da média: ')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media_faturamento][['Produto']])


