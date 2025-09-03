# 33
nome = input('Digite seu nome completo: ').strip()
print(f'Tudo em maiúsculo: {nome.upper()}')
print(f'Tudo em minúsculo: {nome.lower()}')
print(f'Quantidade de letras (sem espaço): {len(nome) - nome.count(" ")}')
print(f'Quantidade de letras no primeiro nome: {nome.find(" ")}\n')

# 34
num = int(input('Digite um número: '))
uni = num // 1 % 10
dez = num // 10 % 10
cen = num // 100 % 10
mil = num // 1000 % 10
print(f'Analisando o número: {num}\nUnidade: {uni}\nDezena: {dez}\nCentena: {cen}\nMilhar: {mil}\n')

# 35
cidade = str(input('Digite o nome da sua cidade: ')).strip()
print(f'Sua cidade tem Santo? {cidade[:5].upper() == "SANTO"}\n')

# 36
nome = str(input('Digite o seu nome completo: ')).strip()
print(f'Seu nome tem Silva? {"silva" in nome.lower()}\n')

# 37
frase = str(input('Digite uma frase: ')).strip().lower()
print(f'A letra "o" apareceu: {frase.count("o")} vezes.')
print(f'A letra "o" apareceu pela primeira vez: {frase.find("o")+1}º posição.')
print(f'A letra "o" apareceu pela última vez: {frase.rfind("o")+1}º posição.\n')

# 38
nome1 = str(input('Digite o seu nome completo: ')).strip().upper()
nome = nome1.split()
print(F'Primeiro nome: {nome[0]}\nÚltimo nome: {nome[-1]}')