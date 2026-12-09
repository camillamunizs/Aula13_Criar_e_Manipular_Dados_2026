import pandas as pd 

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas)  

# Unidades vendidas
print('\nTotal de Unidades Vendidas ')
print(f'Total: {df_vendas ['Unidades Vendidas'].sum()}')


# Média de preços dos produtos
print('\n\nMédia de Preços dos Produtos')
print(f'Valor: R$ {df_vendas["Preco por Unidade (R$)"].mean()} ')


# Menor valor de faturamento 
print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].min()}')


# Maior valor de faturamento 
print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].max()}')


print('\n\nProdutos com Nível de Satisfação Baixo')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])


print('\n\nMédia de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].mean()}')

print('\n\nProdutos com Faturamento acims da Média')
print(df_vendas[df_vendas ['Faturamento Total (R$)']> 413])











