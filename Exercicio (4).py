# Cruzamento de Dados (Merge) de Múltiplos Arquivos
# Pergunta: Imagine que você extraiu duas tabelas diferentes de um sistema: uma contendo o ID do usuário e seu e-mail, e outra contendo o ID do usuário e as permissões de acesso. Faça a mesclagem (merge) dessas tabelas usando o ID como chave para criar um banco de dados unificado.

import pandas as pd # Única biblioteca necessária para cruzamento (merge) de DataFrames

# 1. Simulação do primeiro arquivo/tabela extraída (Dados Cadastrais)
tabela_cadastros = pd.DataFrame({
    'ID_Usuario': [101, 102, 103, 104],
    'Nome': ['Alice', 'Bruno', 'Carla', 'Diego'],
    'Email': ['alice@email.com', 'bruno@email.com', 'carla@email.com', 'diego@email.com']
})

# 2. Simulação do segundo arquivo/tabela extraída (Permissões de Sistema)
# Note que o ID 104 não está nesta tabela, e há um ID 105 que não está na primeira tabela.
tabela_permissoes = pd.DataFrame({
    'ID_Usuario': [101, 102, 103, 105],
    'Nivel_Acesso': ['Admin', 'Editor', 'Leitor', 'Admin'],
    'Ativo': [True, True, False, True]
})

print("--- Tabela 1: Cadastros ---")
print(tabela_cadastros)
print("\n--- Tabela 2: Permissões ---")
print(tabela_permissoes)

# 3. Realizar o Merge (Cruzamento/PROCV) usando a coluna 'ID_Usuario'
# how='inner' significa que apenas os IDs que existem em AMBAS as tabelas serão mantidos.
df_unificado_inner = pd.merge(tabela_cadastros, tabela_permissoes, on='ID_Usuario', how='inner')
print("\n--- DataFrame Unificado (Inner Join - Apenas Correspondências Exatas) ---")
print(df_unificado_inner)

# 4. Realizar o Merge preservando todos os usuários da base de cadastros (Left Join)
# how='left' mantém todos os registros da tabela da esquerda (cadastros), 
# preenchendo com NaN os dados faltantes da tabela da direita (permissões).
df_unificado_left = pd.merge(tabela_cadastros, tabela_permissoes, on='ID_Usuario', how='left')
print("\n--- DataFrame Unificado (Left Join - Mantém todos os Cadastros) ---")
print(df_unificado_left)

# 5. Preencher os dados de acesso ausentes (NaN resultantes do Left Join) com valores padrão
# Usamos um dicionário no fillna() para especificar o valor de preenchimento de cada coluna afetada.
valores_padrao = {'Nivel_Acesso': 'Sem Acesso', 'Ativo': False}
df_unificado_left.fillna(value=valores_padrao, inplace=True)

print("\n--- DataFrame Unificado Final (Valores Nulos Tratados) ---")
print(df_unificado_left)