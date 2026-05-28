import pandas as pd
import numpy as np


df_planilha_custos = pd.read_csv('planilha_de_custos.csv')

df_planilha_custos['Custo Total (R$)'] = (df_planilha_custos['Preco de Compra (R$)'] + (df_planilha_custos['Preco de Compra (R$)'] * df_planilha_custos['Imposto (%)'] / 100) + df_planilha_custos['Frete (R$)'] + df_planilha_custos['Taxa Operacional (R$)'])


print('\nColunas: Produto e Custo Total')
print(50*'-')
print(df_planilha_custos[['Produto', 'Custo Total (R$)']].head())


array_custo_total = np.array(df_planilha_custos['Custo Total (R$)'])

media = np.mean(array_custo_total)


mediana = np.median(array_custo_total)

print('\nMédias e Tendência Central')
print(50*'-')
print(f'Média: {media:.2f}')
print(f'Tendência Central: {mediana:.2f}')


q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print('\nMedidas de Posição (Quartil)')
print(50*'-')
print(f'\nQ1: {q1:.2f}')
print(f'Q2: {q2:.2f}')
print(f'Q3: {q3:.2f}')

print('\nMenores')
print(50*'-')
print(df_planilha_custos[df_planilha_custos['Custo Total (R$)']] < q1)


print('\nMaiores')
print(50*'-')
print(df_planilha_custos[df_planilha_custos['Custo Total (R$)']] > q3)


