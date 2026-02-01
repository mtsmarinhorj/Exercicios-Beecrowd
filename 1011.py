# -*- coding: utf-8 -*-
# Lê o valor do raio
raio = float(input())

# Define o valor de pi
pi = 3.14159

# Calcula o volume
# Dica: use 4/3.0 para garantir que o Python trate como divisão de ponto flutuante
volume = (4/3.0) * pi * (raio ** 3)

# Imprime o resultado com 3 casas decimais
print(f"VOLUME = {volume:.3f}")