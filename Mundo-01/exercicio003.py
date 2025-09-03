# Tipos primitivos são os tipos básicos de dados em Python que usamos para representar valores.

# int   → números inteiros (1, 0, -50)
# float → números com ponto decimal (3.14, -0.5)
# bool  → booleanos (True ou False)
# str   → strings, ou seja, textos ('oi', "123")

# 01 - int
n1 = int(input('Digite um número inteiro: '))
print(f'Quando usamos int, apenas números inteiros são aceitos, números com ponto decimal precisam ser convertidos primeiro.\nEXEMPLO: {n1}\n')

# 02 - float
n2 = float(input('Digite um número: '))
print(f'Quando usamos float, o número sempre vira decimal.\nEXEMPLO: {n2}\n')

# 03 - bool
n3 = bool(input('Digite algo: '))
print(f'Quando usamos bool, ele retorna True se algo foi digitado, e False se não.\nEXEMPLO: {n3}\n')

# 04 - str
classe = str(input('Digite qualquer coisa para mostrar a classe do que foi digitado: '))
print('A classe digitada é:', type(classe))
print('Agora, quando usamos str (ou só input), o que você digita vira texto.\n')

# Exercícios com métodos de strings (is)
n = input('Digite algo: ')
print()
print('É alfanumérico?', n.isalnum())
print('É alfabético?', n.isalpha())
print('Está na tabela ASCII?', n.isascii())
print('É um número?', n.isdigit())
print('Está em minúsculas?', n.islower())
print('É decimal?', n.isdecimal())
print('É um identificador válido?', n.isidentifier())
print('É numérico?', n.isnumeric())
print('É imprimível?', n.isprintable())
print('É só espaço?', n.isspace())
print('Está em formato título?', n.istitle())
print('Está em maiúsculas?', n.isupper())