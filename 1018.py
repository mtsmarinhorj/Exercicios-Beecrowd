# -*- coding: utf-8 -*-

# Lê o valor inteiro
valor = int(input())

# Imprime o valor lido (exigência do problema)
print(valor)

# Lista com as notas disponíveis
notas = [100, 50, 20, 10, 5, 2, 1]

# Loop para processar cada nota
for nota in notas:
    # Calcula quantas notas desse valor cabem no montante atual
    quantidade = valor // nota
    # Atualiza o valor para o que sobrou (o resto)
    valor = valor % nota
    # Imprime o resultado no formato exigido
    print(f"{quantidade} nota(s) de R$ {nota},00")