# -*- coding: utf-8 -*-

# Lê o tempo gasto na viagem (horas)
tempo = int(input())

# Lê a velocidade média (km/h)
velocidade = int(input())

# Calcula a distância percorrida
distancia = tempo * velocidade

# Calcula a quantidade de litros (autonomia de 12 km/L)
litros = distancia / 12.0

# Imprime o resultado com 3 casas decimais
print(f"{litros:.3f}")