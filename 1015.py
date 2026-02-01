# -*- coding: utf-8 -*-

import math

# Lê a primeira linha (x1, y1)
p1 = input().split()
x1 = float(p1[0])
y1 = float(p1[1])

# Lê a segunda linha (x2, y2)
p2 = input().split()
x2 = float(p2[0])
y2 = float(p2[1])

# Calcula a distância usando a fórmula
distancia = math.sqrt(((x2 - x1)**2) + ((y2 - y1)**2))

# Imprime com 4 casas decimais
print(f"{distancia:.4f}")