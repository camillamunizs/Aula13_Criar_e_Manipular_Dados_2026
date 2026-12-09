import pandas as pd

df_planilha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

print(df_planilha_de_custo.head())   # head vazio imprime as 5 primeiras linhas 

# Preparando os dados
df_planilha_de_custo ['Custo total (R$)'] = (
    df_planilha_de_custo['Preco de Compra (R$)'] +
    (df_planilha_de_custo['Preco de Compra (R$)'] * df_planilha_de_custo['Imposto (%)'] /100) +
    df_planilha_de_custo['Frete (R$)'] +
    df_planilha_de_custo['Taxa Operacional (R$)']


)

print('\n\nExibindo os Custos dos Produtos')
print(df_planilha_de_custo[['Produto', 'Custo Total (R$)']])

# Numpy
# Biblioteca p/ trabalhar com calculos no python 

media = np.mean(array_custo)

# Obtendo os Quartis # quantile quebra o quartil 

q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.75
q3 = np.quantile(array_custo_tora)                 )
