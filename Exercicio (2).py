# Agrupamento (Groupby) de Vendas por Categoria
# Pergunta: Dado um histórico de vendas de diferentes filiais, calcule o total de faturamento por filial e descubra qual filial vendeu mais.

import pandas as pd # Para realizar os agrupamentos e agregações

# 1. Tabela com registros de vendas individuais
vendas = {
    'Filial': ['Norte', 'Sul', 'Leste', 'Norte', 'Sul', 'Norte', 'Leste', 'Oeste'],
    'Vendedor': ['Carlos', 'Ana', 'Bia', 'Carlos', 'Diego', 'Bia', 'Ana', 'Diego'],
    'Valor_Venda': [1500, 2300, 1800, 3200, 1200, 800, 2100, 4500]
}

df_vendas = pd.DataFrame(vendas)
print("--- Histórico de Vendas ---")
print(df_vendas)

# 2. Agrupar os dados por Filial e somar os valores das vendas
# groupby('Filial') junta todas as linhas com a mesma filial.
# ['Valor_Venda'].sum() calcula a soma apenas dessa coluna para os grupos.
# reset_index() transforma o resultado de volta em um DataFrame padrão.
faturamento_por_filial = df_vendas.groupby('Filial')['Valor_Venda'].sum().reset_index()

# Renomeamos a coluna para refletir que agora é um total, não uma venda única
faturamento_por_filial.rename(columns={'Valor_Venda': 'Faturamento_Total'}, inplace=True)

print("\n--- Faturamento Total por Filial ---")
print(faturamento_por_filial)

# 3. Identificar a filial com o maior faturamento
# idxmax() encontra o índice da linha com o maior Faturamento_Total
indice_campea = faturamento_por_filial['Faturamento_Total'].idxmax()
filial_campea = faturamento_por_filial.loc[indice_campea]

print("\n--- Resumo ---")
print(f"A filial que mais vendeu foi a '{filial_campea['Filial']}' com um total de R$ {filial_campea['Faturamento_Total']:.2f}.")