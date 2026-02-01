# -*- coding: utf-8 -*-

# Lê o valor total de segundos
segundos_totais = int(input())

# Calcula as horas (1 hora = 3600 segundos)
horas = segundos_totais // 3600
resto = segundos_totais % 3600

# Do que sobrou, calcula os minutos (1 minuto = 60 segundos)
minutos = resto // 60
segundos = resto % 60

# Imprime no formato horas:minutos:segundos
print(f"{horas}:{minutos}:{segundos}")