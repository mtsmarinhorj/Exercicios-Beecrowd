# -*- coding: utf-8 -*-

import math

# Lê os três valores na mesma linha
linha = input().split()
a = int(linha[0])
b = int(linha[1])
c = int(linha[2])

# Encontra o maior entre A e B usando a fórmula
maior_ab = (a + b + abs(a - b)) / 2

# Agora encontra o maior entre o resultado anterior e o C
resultado_final = (maior_ab + c + abs(maior_ab - c)) / 2

# Imprime como inteiro (int) pois o enunciado pede o valor exato
print(f"{int(resultado_final)} eh o maior")