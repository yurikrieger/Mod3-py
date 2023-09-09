#Controle de Estoque e Valor Total Pergunta: Crie um script que receba listas de produtos, quantidades em estoque e preços unitários. Calcule o valor total em estoque por produto, identifique o produto mais caro e filtre os produtos que estão com estoque baixo (menos de 10 unidades).

import pandas as pd # Para manipulação tabular dos dados do estoque
import numpy as np # Para funções numéricas auxiliares, se necessário

# 1. Definição dos dados através de listas separadas
produtos = ['Teclado', 'Mouse', 'Monitor', 'Cadeira', 'Headset']
quantidades = [50, 8, 15, 4, 30]
precos = [120.50, 45.00, 850.00, 1200.00, 250.00]

# 2. Construção do DataFrame agrupando as listas em um dicionário
df_estoque = pd.DataFrame({
    'Produto': produtos,
    'Quantidade': quantidades,
    'Preco_Unitario': precos
})
print("--- Tabela de Estoque Atual ---")
print(df_estoque)

# 3. Calcular o valor total de cada produto no estoque (Quantidade * Preço)
# O Pandas permite realizar operações matemáticas diretamente entre colunas
df_estoque['Valor_Total_Estoque'] = df_estoque['Quantidade'] * df_estoque['Preco_Unitario']

# 4. Encontrar o produto com o maior preço unitário
# idxmax() retorna o índice da linha que contém o maior valor na coluna especificada
indice_mais_caro = df_estoque['Preco_Unitario'].idxmax()
produto_mais_caro = df_estoque.loc[indice_mais_caro] # loc[] acessa a linha completa pelo índice
print(f"\n--- Produto mais caro da loja ---")
print(f"Produto: {produto_mais_caro['Produto']} | Preço: R$ {produto_mais_caro['Preco_Unitario']:.2f}")

# 5. Filtrar produtos com estoque baixo (Quantidade < 10)
estoque_baixo = df_estoque[df_estoque['Quantidade'] < 10]
print("\n--- Alerta: Produtos com Estoque Baixo (< 10 unidades) ---")
print(estoque_baixo[['Produto', 'Quantidade']]) # Exibe apenas as colunas de nome e quantidade