# -*- coding: utf-8 -*-

# Lê as duas notas como ponto flutuante (double precision)
A = float(input())
B = float(input())

# Calcula a média ponderada
# Multiplicamos cada nota pelo seu peso e dividimos pela soma dos pesos (11)
media = (A * 3.5 + B * 7.5) / 11.0

# Imprime com 5 casas decimais conforme exigido
print(f"MEDIA = {media:.5f}")