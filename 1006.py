# -*- coding: utf-8 -*-

# Lê as três notas
A = float(input())
B = float(input())
C = float(input())

# Cálculo da média ponderada (dividido por 10)
media = (A * 2 + B * 3 + C * 5) / 10.0

# Formata com 1 casa decimal
print(f"MEDIA = {media:.1f}")