# -*- coding: utf-8 -*-

# Lê o número do funcionário (inteiro)
numero = int(input())

# Lê a quantidade de horas (inteiro)
horas = int(input())

# Lê o valor por hora (float)
valor_por_hora = float(input())

# Calcula o salário
salario = horas * valor_por_hora

# Imprime o número do funcionário
print(f"NUMBER = {numero}")

# Imprime o salário formatado com 2 casas decimais
print(f"SALARY = U$ {salario:.2f}")