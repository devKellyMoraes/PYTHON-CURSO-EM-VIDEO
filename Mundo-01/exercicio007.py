# A importância da função: from '+ modulo' import '+ algo relacionado ao módulo importado'
from math import sqrt, floor, ceil, trunc, hypot

# 24
n1 = int(input('Digite um número: '))
r1 = sqrt(n1)
print(f'A raiz é: {r1:.2f}\n')

# 25
n2 = int(input('Digite um número: '))
r2 = sqrt(n2)
print(f'A raiz é: {floor(r2)}\n')  # floor arredonda para baixo

# 26
n3 = int(input('Digite um número: '))
r3 = sqrt(n3)
print(f'A raiz é: {ceil(r3)}\n')  # ceil arredonda para cima

# 27
n4 = float(input('Digite um número: '))
int1 = trunc(n4)  # remove a parte decimal
print(f'A parte inteira é: {int1}\n')

# 28
cat_op = float(input('Cateto oposto: '))
cat_ad = float(input('Cateto adjacente: '))
hip = hypot(cat_op, cat_ad)
print(f'A hipotenusa calculada a partir dos catetos oposto e adjacente é: {hip:.2f}\n')
