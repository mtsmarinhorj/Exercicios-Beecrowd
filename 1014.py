# -*- coding: utf-8 -*-

# Lê a distância total (inteiro)
X = int(input())

# Lê o total de combustível (float)
Y = float(input())

# Calcula o consumo médio
consumo = X / Y

# Imprime com 3 casas decimais e o 'km/l'
print(f"{consumo:.3f} km/l")