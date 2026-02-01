# -*- coding: utf-8 -*-

# Lê o nome (embora não usemos no cálculo, precisa ler para o ponteiro do input andar)
nome = input()

# Lê o salário fixo e o total de vendas
salario_fixo = float(input())
vendas = float(input())

# Calcula a comissão (15% = 0.15)
comissao = vendas * 0.15

# Calcula o total final
total = salario_fixo + comissao

# Imprime com duas casas decimais
print(f"TOTAL = R$ {total:.2f}")