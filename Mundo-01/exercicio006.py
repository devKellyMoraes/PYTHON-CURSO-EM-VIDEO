# A importância da função: 'import' + módulo
import math  # importando o módulo de matemática

# 20
n1 = int(input('Digite um número: '))
r1 = math.sqrt(n1)
print(f'A raiz é: {r1:.2f}!\n')

# 21
n2 = int(input('Digite um número: '))
r2 = math.sqrt(n2)
# math.ceil arredonda para o número inteiro maior
print(f'A raiz é: {math.ceil(r2)}\n')

# 22
n3 = int(input('Digite um número: '))
r3 = math.sqrt(n3)
# math.floor arredonda para o número inteiro menor
print(f'A raiz é: {math.floor(r3)}\n')

# 23
ang = float(input('Digite o ângulo: '))
sen = math.sin(math.radians(ang))
cos = math.cos(math.radians(ang))
tan = math.tan(math.radians(ang))
print(f'SENO: {sen:.2f}\nCOSSENO: {cos:.2f}\nTANGENTE: {tan:.2f}\n')
