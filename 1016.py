# -*- coding: utf-8 -*-

# Lê a distância desejada (em km)
distancia = int(input())

# Como ele se afasta 1km a cada 2 minutos, basta multiplicar por 2
tempo = distancia * 2

# Imprime o resultado seguido da palavra 'minutos'
print(f"{tempo} minutos")