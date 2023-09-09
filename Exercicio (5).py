# Filtragem de Arrays com NumPy (Máscaras Booleanas)
# Pergunta: Trabalhando diretamente com um array do NumPy (útil para performance em grandes volumes de dados numéricos), crie um array de 20 números inteiros aleatórios. Crie uma máscara booleana para encontrar todos os números pares maiores que 10 e os substitua por -1.

import numpy as np # Importa numpy, focado em arrays e cálculos de alta performance

# 1. Garantir que os dados aleatórios sejam reprodutíveis (mesmo resultado toda vez que rodar)
np.random.seed(42) # A "semente" fixa o gerador de números aleatórios

# 2. Criar um array NumPy com 20 inteiros aleatórios variando de 1 a 50
array_numeros = np.random.randint(1, 51, size=20)
print(f"Array original:\n{array_numeros}")

# 3. Criar uma Máscara Booleana (Boolean Mask)
# Máscaras são arrays de Verdadeiro/Falso do mesmo tamanho do array original.
# Queremos números que sejam pares (resto da divisão por 2 seja 0) E (operador '&' no NumPy) maiores que 10.
# Importante: No NumPy, ao combinar condições bit a bit (&, |), é obrigatório usar parênteses em cada condição.
mascara = (array_numeros % 2 == 0) & (array_numeros > 10)

# Mostrando como a máscara funciona nos bastidores (True onde a condição foi atendida)
print(f"\nMáscara booleana (Pares e > 10):\n{mascara}")

# 4. Extrair os valores que atendem à condição usando a máscara como índice
valores_filtrados = array_numeros[mascara]
print(f"\nValores que atendem à condição (Pares e > 10):\n{valores_filtrados}")

# 5. Substituir os valores no array original
# Onde a máscara for True, o valor original será substituído por -1
array_numeros[mascara] = -1

print(f"\nArray final modificado:\n{array_numeros}")