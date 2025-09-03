# Exemplos: Fatiamento

frase = 'Curso em Video Python'
print(frase[9], '\n') # apenas o caracter na posição 9

# a contagem começa do 0
print(frase[2:4], '\n') # do 2 ao 3
print(frase[9:21], '\n') # do 9 ao 20
print(frase[9:21:2], '\n') # do 9 ao 20, pulando de 2 em 2
print(frase[:5], '\n') # do 0 ao 4
print(frase[15:], '\n') # do 15 até o final
print(frase[9::3], '\n') # do 9 até o final, pulando de 3 em 3

# Análise
print(len(frase), '\n') # quantidade de caracteres
print(frase.count('o'), '\n') # quantos 'o' tem

# letra maiuscula não e a mesma coisa de letra minuscula
print(frase.count('o', 0, 13), '\n') # quantos 'o' tem, do 0 ao 12
print(frase.find('deo'), '\n') # posição onde começa 'deo'
print(frase.find('Android'), '\n') # não encontrado -> -1

print('Curso' in frase, '\n') # existe 'Curso' na frase?

# Transformação
print(frase.replace('Python', 'Android'), '\n') # troca palavras
print(frase.upper(), '\n') # tudo em maiúsculo
print(frase.lower(), '\n') # tudo em minúsculo
print(frase.capitalize(), '\n') # só a primeira em maiúsculo
print(frase.title(), '\n') # primeira letra de cada palavra em maiúsculo
print(frase.upper().count('O'), '\n') # tudo em maiúsculo e quantos 'O'

frase1 = '   Curso em Video Python   '
print(frase1.strip(), '\n') # remove espaços dos dois lados
print(frase1.rstrip(), '\n') # remove os espaços da direita
print(frase1.lstrip(), '\n') # remove os espaços da esquerda

# Divisão e Junção
print(frase.split(), '\n') # divide por palavra
print('.'.join(frase)) # junta letra por letra com ponto
print('-'.join(frase.split()), '\n') # junta as palavras com hífen
print('|'.join(frase.split()), '\n') # junta as palavras com pipe

divido = frase.split()
print(divido[0]) # mostra a primeira palavra: 'Curso'
print(divido[2][3], '\n') # mostra a quarta letra da terceira palavra: 'e'

# CURIOSIDADE
'''
OI 
COMO
VAI
VOCE
TUDO
BEM?
''' # 3 aspas transforma em anotação