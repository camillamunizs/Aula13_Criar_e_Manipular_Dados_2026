import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
# print(df_vendas.head(10))

# Exibindo mais de uma série
print(df_vendas [['Produto', 'Faturamento Total (R$)']])  


print('\n\nTotal do Faturamento: ')
print(f'Total: R$ {df_vendas ['Faturamento Total (R$)'].sum()}')


print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].max()}') # maior valor

print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].min()}') # menor valor

print('\n\nMédia do Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].mean()}')   #media 


print('\n\nProdutos com Nível de Satisfação Alto')
print(df_vendas[df_vendas['Satisfacao'] == "ALTO"])